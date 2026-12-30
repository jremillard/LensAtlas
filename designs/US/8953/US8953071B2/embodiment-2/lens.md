# Camera lens for a curved image sensor, 36.45 mm, f/2.85

- lens: US8953071B2/embodiment-2
- source: US8953071B2
- example: Embodiment 2, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.45
- f_number: 2.85
- half_field_deg: 32.76
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for an image sensor that is curved like a bowl, with a radius of 100 mm. The
curved image lets the lens do with few elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.76 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -100, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.001 | 2.302 | 1.72903 / 54.041 | element 1, asphere |
| 2 | 37.526 | 0.86 | air | asphere |
| 3 | 41.071 | 1.5 | 1.68893 / 31.161 | element 2, asphere |
| 4 | 21.996 | 3 | air | asphere |
| 5 | infinity | 3.5 | air | stop |
| 6 | -31.783 | 1 | 1.75211 / 25.048 | element 3 |
| 7 | 51.595 | 4.8 | 1.85135 / 40.100 | element 4 |
| 8 | -21.47 | 26 | air | asphere |
| 9 | infinity | 0.8 | 1.51680 / 64.200 | filter |
| 10 | infinity | 3.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -6.30497E-05 | -6.72635E-07 | -2.13264E-09 |
| 2 | 0 | -5.11124E-05 | -1.22401E-06 | 5.27413E-09 |
| 3 | 0 | 3.23238E-04 | -3.12676E-06 | 8.16335E-09 |
| 4 | 0 | 3.80955E-04 | -2.00733E-06 | -1.00396E-08 |
| 8 | 0 | -7.75288E-07 | -4.85265E-08 | 6.04532E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.45 | mm | 0.146 | printed | table 5 |
| bf | paraxial image distance from the last surface |  | 3.5 | mm | 0.036 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is printed as -51.595. It is read as +51.595: the focal length and image
  distance follow only with this sign.
- In the row of surface 8 the aspheric table prints "-2.14698E+01" as K, which is the radius of this
  surface once more. The next three numbers are read as A4, A6 and A8. The light then comes together
  sharply on the curved image.
- The table was read by an AI from the text of the patent and traced before it was taken.
