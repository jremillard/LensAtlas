# Wide-angle lens for a simple camera, 2 elements, 25 mm, f/11

- lens: US5689376A/table-5
- source: US5689376A
- example: Table 5 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 11
- half_field_deg: 37.47
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Two element optical system, a camera using
it and method of making the camera". It has 2 elements and 2 aspheric surfaces. The focal length is
25 mm at f/11, with a half field of 37.47 degrees.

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
- Half field: 37.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.533826 | 2.096 | 1.493777 / 57.4 | element 1, asphere |
| 2 | 6.792772 | 1.7 | air | asphere |
| 3 | infinity | 1.495 | air | stop |
| 4 | -9.4498 | 1.633 | 1.594949 / 30.9 | element 2 |
| 5 | -7.5687 | 20.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.2344171 | -3.280856E-04 | 3.195396E-05 | -9.24991E-06 | 9.636781E-07 | -3.227695E-08 | -1.757111E-09 | 1.697079E-10 | -4.888296E-12 |
| 2 | 4.7899866 | 0 | 0 | 0 | 4.785053E-06 | 1.724156E-07 | -1.222265E-07 | -1.43765E-08 | 4.033898E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Table 5 in text.md |
| bf | paraxial focus from the last surface |  | 20.44 | mm | 0.012 | printed | Table 5 in text.md |
| front_focus | distance from surface 1 to the front focal point, in front of the lens |  | 22.78 | mm | 0.012 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film lies on a cylinder with a radius of -120 mm along the long side of the picture. LensAtlas
  has no line for that; the image plane here is flat, at the printed back focus. The patent prints
  the best focus as +.21 mm from there.
- Focal length, back focus and front focus follow to the last printed digit with the indexes for
  546.1 nm.
- The patent also prints the picture sharpness (MTF) at the best focus: not entered.
- The coefficients D, E, F ... of the patent are A4, A6, A8 and so on.
- With surface 2 the terms D, E and F are printed as zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
