# Wide-angle lens, 4 elements, 0.753 mm, f/2.89

- lens: US8576501B2/example-4
- source: US8576501B2
- example: Numerical Example 4, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.753
- f_number: 2.89
- half_field_deg: 103.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system, image
pickup lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric
surfaces. The focal length is 0.753 mm at f/2.89, with a half field of 103.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103.802 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.999 | 1.1 | 1.883 / 40.81 | element 1 |
| 2 | 3.837 | 2.69 | air |  |
| 3 | 29.399 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.016 | 0.799 | air | asphere |
| 5 | 1.962 | 1.747 | 1.632 / 23.41 | element 3, asphere |
| 6 | -5.019 | 0.64 | air | asphere |
| 7 | infinity | 0.478 | air | stop |
| 8 | 4.008 | 1.461 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.098 | 0.565 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 47 |  |
| 11 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -30 | -5.4043E-03 | 4.0794E-05 | 5.0085E-05 | -3.0399E-06 | 0 |
| 4 | -2.0788 | 2.474E-01 | -1.7754E-01 | 5.7603E-02 | -6.9424E-03 | 0 |
| 5 | 0 | 5.5106E-02 | -6.3595E-02 | 2.4535E-02 | -3.6937E-03 | 0 |
| 6 | 0 | 4.9789E-02 | -3.3464E-02 | 2.1739E-02 | -9.4383E-03 | 1.9006E-03 |
| 8 | 0 | -1.2333E-01 | 1.7672E-01 | -2.1232E-01 | 8.5862E-02 | 0 |
| 9 | -2 | -7.5634E-02 | 5.8591E-02 | -2.2662E-02 | 1.3248E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.753 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.43 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
