# Wide-angle lens for a simple camera, 2 elements, 28 mm, f/8

- lens: US5689376A/table-9
- source: US5689376A
- example: Table 9 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 8
- half_field_deg: 31.46
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Two element optical system, a camera using
it and method of making the camera". It has 2 elements and 2 aspheric surfaces. The focal length is
28 mm at f/8, with a half field of 31.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm, the main wavelength of the patent, which prints it for the
  plastics. The Abbe number is the usual one at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.57522 | 3.33 | 1.4996 / 67 | element 1 |
| 2 | 12.3004 | 2.812 | air |  |
| 3 | infinity | 2.852 | air | stop |
| 4 | -6.099819 | 2.92 | 1.594949 / 30.9 | element 2, asphere |
| 5 | -7.204102 | 17.38 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.35242E-03 | -1.16453E-04 | 7.68505E-06 | -1.38687E-06 | -1.52614E-08 | 0 |
| 5 | -1 | -6.65248E-04 | -4.64725E-05 | 4.76272E-06 | -4.53774E-07 | 1.95948E-08 | -3.85981E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | Table 9 in text.md |
| bf | paraxial focus from the last surface |  | 17.38 | mm | 0.012 | printed | Table 9 in text.md |
| front_focus | distance from surface 1 to the front focal point, in front of the lens |  | 25.96 | mm | 0.012 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film lies on a cylinder with a radius of -120 mm along the long side of the picture. LensAtlas
  has no line for that; the image plane here is flat, at the printed back focus. The patent prints
  the best focus as +.00 mm from there.
- Focal length, back focus and front focus follow to the last printed digit with the indexes for
  546.1 nm. The front lens is Schott BK10, printed with 1.498; used here: 1.49960, the value of this
  glass at 546.1 nm. The three printed distances confirm it.
- The patent also prints the picture sharpness (MTF) at the best focus: not entered.
- The coefficients D, E, F ... of the patent are A4, A6, A8 and so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
