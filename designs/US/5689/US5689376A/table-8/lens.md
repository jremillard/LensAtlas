# Wide-angle lens for a simple camera, 2 elements, 24 mm, f/8

- lens: US5689376A/table-8
- source: US5689376A
- example: Table 8 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 8
- half_field_deg: 35.15
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Two element optical system, a camera using
it and method of making the camera". It has 2 elements and 3 aspheric surfaces. The focal length is
24 mm at f/8, with a half field of 35.15 degrees.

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
- Half field: 35.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.71858 | 2.85 | 1.493777 / 57.4 | element 1, asphere |
| 2 | 9.94649 | 1.517 | air |  |
| 3 | infinity | 1.883 | air | stop |
| 4 | -5.998261 | 2.5 | 1.594949 / 30.9 | element 2, asphere |
| 5 | -6.627301 | 17.24 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1739281 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.7696216 | -1.173103E-03 | -2.937716E-04 | 4.321027E-05 | -4.805751E-06 | -1.248107E-06 | 4.331939E-08 | 3.983943E-08 | -3.217884E-09 |
| 5 | 0.5900456 | -1.622863E-04 | -2.936541E-05 | 9.085097E-07 | -1.776793E-07 | 1.499098E-08 | -4.056008E-10 | -7.30991E-11 | 3.466098E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | Table 8 in text.md |
| bf | paraxial focus from the last surface |  | 17.24 | mm | 0.012 | printed | Table 8 in text.md |
| front_focus | distance from surface 1 to the front focal point, in front of the lens |  | 21.96 | mm | 0.012 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film lies on a cylinder with a radius of -120 mm along the long side of the picture. LensAtlas
  has no line for that; the image plane here is flat, at the printed back focus. The patent prints
  the best focus as -.07 mm from there.
- Focal length, back focus and front focus follow to the last printed digit with the indexes for
  546.1 nm.
- The patent also prints the picture sharpness (MTF) at the best focus: not entered.
- The coefficients D, E, F ... of the patent are A4, A6, A8 and so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
