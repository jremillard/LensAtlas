# Eyepiece for an electronic viewfinder, 3 elements

- lens: US9454062B2/example-3
- source: US9454062B2
- example: Example 3, in text.md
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
| 1 | infinity | 19 | air | stop |
| 2 | 9.3659 | 3.9 | 1.52444 / 56.21 | asphere |
| 3 | -162.5158 | 3.2 | air |  |
| 4 | 351.8917 | 2 | 1.60737 / 27.03 |  |
| 5 | 8.2614 | 4.9 | air | asphere |
| 6 | 13.1935 | 2.6 | 1.52444 / 56.21 |  |
| 7 | 549.7055 | 11.6 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.33261 | -9.0632E-06 | 8.847E-08 | -3.7156E-09 |
| 5 | 0.10431 | 1.3E-04 | 1.2165E-06 | 3.8906E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the display from the last surface | light from the object distance given above | 11.6 | mm | 0.114 | printed | lens table in text.md |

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
- The patent prints the focal lengths of the three single lenses: 25.7331, -13.96 and 17.019 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
