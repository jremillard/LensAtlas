# Zoom lens, 11 elements, 9.24 to 52.49 mm, f/1.43 to 1.85

- lens: US4934795A/embodiment-6
- source: US4934795A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.24 to 52.49
- f_number: 1.43 to 1.85
- half_field_deg: 24.81 to 4.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 9.24 to 52.49 mm at f/1.43 to 1.85, with a half field of 24.81 to 4.26
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 9.24 | 1.43 | 24.81 | 1.3 | 18.148 | 9.508 | 4.378651 |
| 2 | 22.2 | not given | not given | 13.813 | 13.373 | 1.771 | 4.33177 |
| 3 | 52.49 | 1.85 | 4.26 | 19.191 | 1.05 | 8.715 | 4.363696 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.4264 | 0.9 | 1.805 / 25.4 | element 1 |
| 2 | 30.0901 | 7.22 | 1.516 / 64.1 | element 2 |
| 3 | -118.456 | 0.1 | air |  |
| 4 | 25.8903 | 4.857 | 1.691 / 54.8 | element 3 |
| 5 | 121.226 | d5 | air |  |
| 6 | 104.007 | 0.9 | 1.72 / 50.3 | element 4 |
| 7 | 10.3313 | 2.982 | air |  |
| 8 | -14.0556 | 0.6 | 1.728 / 50.6 | element 5, asphere |
| 9 | 13.6679 | 2.377 | 1.847 / 23.8 | element 6 |
| 10 | -947.418 | d10 | air |  |
| 11 | 72.7809 | 3 | 1.697 / 55.5 | element 7 |
| 12 | -43.6968 | d12 | air |  |
| 13 | infinity | 8.426 | air | stop |
| 14 | 13.9159 | 8.8 | 1.806 / 40.9 | element 8 |
| 15 | -30.8763 | 0.509 | air |  |
| 16 | -19.3626 | 1 | 1.844 / 23.8 | element 9, asphere |
| 17 | 10.1636 | 2.484 | air |  |
| 18 | 19.0335 | 6.1 | 1.804 / 46.5 | element 10 |
| 19 | -19.0335 | 5 | air |  |
| 20 | infinity | 7.5 | 1.516 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.3254 | -4.431E-05 | -1.143E-06 | 1.39E-08 | 0 |
| 16 | -0.0667 | -5.555E-05 | 1.49E-06 | -8.421E-09 | 5.381E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.24 | mm | 0.037 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 52.49 | mm | 0.21 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The equation of the aspheres is only a picture in the text. D, E, F and G are taken as the terms
  of 4th, 6th, 8th and 10th order and K as the conic constant; with this reading axis rays of the
  full aperture focus within about 0.1 mm at all three positions.
- S numbers after the diaphragm are one lower than the surface numbers here, because the diaphragm
  has a row of its own.
- The surface table is taken from the claims; in the description it is a picture (figure).
- F of surface S15 is -0.8421E-8 in the description and +0.8421E-8 in the claim. The minus sign is
  right (axis rays; the same sign as in embodiment 7).
- The printed back focal lengths (14.34, 14.29, 14.3) are counted in air from the last lens, without
  the plane block; they agree with the block and the focus here.
- The table was read by an AI from the text of the patent and traced before it was taken.
