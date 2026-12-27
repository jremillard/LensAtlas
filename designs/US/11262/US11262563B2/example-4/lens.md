# Camera lens, 8 elements, 20.875 mm, f/2.06

- lens: US11262563B2/example-4
- source: US11262563B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.875
- f_number: 2.06
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 20.875 mm at f/2.06, with a half field of 33.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.56995 | 0.53 | 1.68695 / 30.67 | element 1 |
| 2 | 12.47933 | 2.4 | 1.883 / 39.22 | element 2 |
| 3 | 50.00116 | 1 | air |  |
| 4 | infinity | 5.681 | air | stop |
| 5 | -12.44672 | 0.52 | 1.74304 / 27.33 | element 3 |
| 6 | 13.26214 | 3.909 | 1.883 / 39.22 | element 4 |
| 7 | -46.78914 | 0.2 | air |  |
| 8 | 25.16512 | 4.889 | 1.86251 / 41.75 | element 5, asphere |
| 9 | -17.68381 | 1.173 | air | asphere |
| 10 | -31.75573 | 2.57 | 1.5176 / 63.5 | element 6, asphere |
| 11 | -95.58334 | 6.2 | air | asphere |
| 12 | -11.29951 | 0.61 | 1.62477 / 35.52 | element 7 |
| 13 | -62.36522 | 0.15 | air |  |
| 14 | 219.94552 | 1.65 | 1.48749 / 70.24 | element 8 |
| 15 | infinity | 1.548 | air |  |
| 16 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 2.7557228E-06 | 7.4158631E-08 | 5.9431542E-09 | -1.0827947E-10 | 1.2249662E-12 | -1.9477283E-14 | 4.4573666E-16 |
| 9 | 0 | 1.6407358E-04 | -3.3873613E-07 | -1.9873992E-09 | 3.1430137E-10 | -6.350909E-12 | 6.4091825E-14 | -2.6494196E-16 |
| 10 | 0 | 1.655967E-04 | 7.1339155E-08 | 6.8406721E-10 | 4.1755449E-11 | 8.0023031E-13 | -3.2454279E-15 | -3.0471935E-17 |
| 11 | 0 | 2.0372456E-05 | 1.4728684E-06 | -7.2302917E-09 | 6.4601048E-11 | 1.82657E-13 | 2.2127411E-15 | 1.3090126E-17 |

| surface | A18 | A20 |
|---|---|---|
| 8 | -4.0477453E-18 | 1.1441942E-20 |
| 9 | 1.4342811E-18 | -1.187938E-20 |
| 10 | -2.2505804E-19 | -1.7600906E-22 |
| 11 | 6.1942496E-19 | -9.3692243E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.875 | mm | 0.0835 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.905 | mm | 0.0116 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.9 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 4.01417). The patent means something else, or the number was misread.
