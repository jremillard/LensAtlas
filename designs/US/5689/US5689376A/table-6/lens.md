# Wide-angle lens for a simple camera, 2 elements, 24 mm, f/8

- lens: US5689376A/table-6
- source: US5689376A
- example: Table 6 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 8
- half_field_deg: 35.06
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Two element optical system, a camera using
it and method of making the camera". It has 2 elements and 4 aspheric surfaces. The focal length is
24 mm at f/8, with a half field of 35.06 degrees.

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
- Half field: 35.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.19585 | 2.015 | 1.493777 / 57.4 | element 1, asphere |
| 2 | 9.288639 | 1.552 | air | asphere |
| 3 | infinity | 2.181 | air | stop |
| 4 | -5.33792 | 2.436 | 1.594949 / 30.9 | element 2, asphere |
| 5 | -6.241071 | 17.6 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.390483 | -1.77021E-04 | -2.2604E-06 | -2.49201E-07 | 7.30334E-09 | 0 | 0 |
| 2 | -0.7312 | 1.59045E-04 | 3.2184E-05 | 0 | 0 | 0 | 0 |
| 4 | 0 | -2.32466E-03 | 1.3031E-04 | -1.57243E-04 | 3.44983E-05 | -4.18476E-06 | 1.50329E-07 |
| 5 | 0 | -4.25059E-04 | -5.21314E-05 | 6.6103E-06 | -1.0372E-06 | 6.6985E-08 | -1.94521E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | Table 6 in text.md |
| bf | paraxial focus from the last surface |  | 17.6 | mm | 0.012 | printed | Table 6 in text.md |
| front_focus | distance from surface 1 to the front focal point, in front of the lens |  | 21.96 | mm | 0.012 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film lies on a cylinder with a radius of -120 mm along the long side of the picture. LensAtlas
  has no line for that; the image plane here is flat, at the printed back focus. The patent prints
  the best focus as -.03 mm from there.
- Focal length, back focus and front focus follow to the last printed digit with the indexes for
  546.1 nm.
- The patent also prints the picture sharpness (MTF) at the best focus: not entered.
- The coefficients D, E, F ... of the patent are A4, A6, A8 and so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
