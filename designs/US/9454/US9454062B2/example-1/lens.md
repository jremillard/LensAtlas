# Eyepiece for an electronic viewfinder, 3 elements

- lens: US9454062B2/example-1
- source: US9454062B2
- example: Example 1, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Nikon from the patent "Observation optical system,
viewfinder equipped with observation optical system and method for manufacturing observation optical
system". It has 3 elements with 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Field: image heights up to 6.3.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.5 | air | stop |
| 2 | 10.6223 | 5 | 1.52444 / 56.21 | asphere |
| 3 | -44.4703 | 2.3 | air |  |
| 4 | 79.5 | 2 | 1.58276 / 30.33 |  |
| 5 | 6.3017 | 2.5 | air | asphere |
| 6 | 12.083 | 4 | 1.52444 / 56.21 |  |
| 7 | -40.2 | 12.2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.9235 | -1.0462E-05 | -2.9625E-07 | 8.3646E-10 |
| 5 | -0.62759 | 6.2397E-05 | -6.455E-07 | -2.6617E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the display from the last surface | light from the object distance given above | 12.2 | mm | 0.094 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 8 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye. The image heights go up to the half diagonal of the display.
- The patent prints the focal lengths of the three single lenses: 18.194, -11.86 and 16.876 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
