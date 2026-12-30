# Mirror and lens system that images a line of laser diodes, 0.5x, NA 0.6

- lens: US4863249A/table
- source: US4863249A
- example: The table, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

Images a short row of diodes 2.4 mm long at half size and with a very wide light cone. The diodes
sit on a thin glass plate between a hollow mirror and the lenses and shine to the mirror. The mirror
makes the light parallel and sends it back past the diodes into three lenses. The mirror cancels
most of the image curvature, so three lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent names only the glasses and no wavelength. The refractive indices are from the glass
  catalogs for 780 nm, a usual wavelength of laser diodes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 28.52 from surface 1.
- Stop: -57.049 behind surface 1, calculated.
- Numerical aperture at the object 0.3.
- Field: object heights up to 1.2.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -57.049 | -28.52 | mirror | mirror, surface 13 in the patent |
| 2 | sphere | infinity | -0.15 | 1.516617 | plate with the diode line |
| 3 | sphere | infinity | -23.5 | air |  |
| 4 | sphere | -25.3 | -3.5 | 1.484686 | acrylic glass (PMMA) |
| 5 | even asphere | -69.283 | -18.25 | air | aspheric |
| 6 | sphere | -41.867 | -3 | 1.557486 |  |
| 7 | sphere | 27.1888 | -0.1 | air |  |
| 8 | sphere | -8.7852 | -10 | 1.557486 |  |
| 9 | sphere | -10.669 | -0.72 | air |  |
| 10 | sphere | infinity | -3.2 | 1.613741 | cover plate F6 |
| 11 | sphere | infinity | 0.274 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.59E-05 | -4.506E-08 | -1.171E-10 | -1.282E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | absolute value | 0.5 |  | 0.004 | printed | text, "the linear magnification is 1/2" |
| na | numerical aperture at the image | ray with NA 0.3 at the diodes | 0.6 |  | 0.006 | printed | summary of the invention |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the cover plate and the image is not printed; 0.274 is calculated. The image lies
  that far inside the plate, so close to its outer face, and the magnification there is -0.497 (the
  patent says 1/2).
- **Corrected:** this space was -0.274 here, on the wrong side of the face of the plate. There the
  light was not sharp (0.26 mm).
- With the printed aspheric terms the light of the whole cone meets within 0.04 mm on the axis;
  without them it is 0.6 mm and with the opposite sign 1.3 mm. The formula of the asphere is missing
  in the text; C1 to C4 are taken as the powers 4, 6, 8 and 10.
- The entrance pupil of the lenses lies in the center of curvature of the mirror, as the text says;
  the distance is the radius of the mirror. The light goes against z there, so the stop is on the
  other side of the diodes.
- The diode line itself stands in the way of the light that comes back; this is not modeled.
- The table was read by an AI from the text of the patent and traced before it was taken.
