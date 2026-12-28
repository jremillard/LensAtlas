# Miniature camera lens, 5 elements, 3.76 mm, f/2.1

- lens: US11092785B2/embodiment-10
- source: US11092785B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.76
- f_number: 2.1
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.76 mm
at f/2.1, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.382 | air | stop |
| 2 | 1.244 | 0.533 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.165 | 0.07 | air | asphere |
| 4 | 9.273 | 0.18 | 1.679 / 18.4 | element 2, asphere |
| 5 | 4.273 | 0.192 | air | asphere |
| 6 | infinity | 0.171 | air |  |
| 7 | -6.814 | 0.294 | 1.679 / 18.4 | element 3, asphere |
| 8 | -7.24 | 0.478 | air | asphere |
| 9 | 4.939 | 0.288 | 1.679 / 18.4 | element 4, asphere |
| 10 | 3.462 | 0.287 | air | asphere |
| 11 | 2.292 | 0.93 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.714 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21373 | -3.427E-02 | 1.9688E-01 | -9.0994E-01 | 2.3767E+00 | -3.7398E+00 | 3.2287E+00 | -1.233E+00 |
| 3 | 13.589 | -1.4565E-01 | 2.7161E-01 | -6.7397E-01 | 1.341E+00 | -1.2523E+00 | -1.5081E-02 | 3.2708E-01 |
| 4 | 72.382 | -1.4115E-01 | 4.7794E-01 | -4.3805E-01 | -2.0002E-01 | 1.9935E+00 | -3.0536E+00 | 1.5015E+00 |
| 5 | -12.945 | -6.6339E-03 | 5.3065E-01 | -1.4021E+00 | 4.6302E+00 | -9.6283E+00 | 1.1322E+01 | -5.0544E+00 |
| 7 | -23.402 | -2.9104E-01 | 1.0163E+00 | -7.492E+00 | 2.9041E+01 | -6.2175E+01 | 6.9087E+01 | -3.0855E+01 |
| 8 | -87.782 | -2.4987E-01 | 2.635E-01 | -7.1521E-01 | 1.4596E-01 | 4.0408E+00 | -9.827E+00 | 1.0202E+01 |
| 9 | -34.761 | -1.9473E-01 | 5.9582E-01 | -1.7981E+00 | 3.3876E+00 | -4.5164E+00 | 3.9669E+00 | -2.1444E+00 |
| 10 | -73.661 | -1.899E-01 | 4.3754E-01 | -6.5777E-01 | 5.3423E-01 | -2.6806E-01 | 8.5084E-02 | -1.587E-02 |
| 11 | -3.3695 | -4.1502E-01 | 3.8315E-01 | -2.3415E-01 | 9.5093E-02 | -2.5115E-02 | 4.2559E-03 | -4.4653E-04 |
| 12 | -1.1545 | -2.2481E-01 | 1.1806E-01 | -4.6137E-02 | 1.0146E-02 | -6.4218E-04 | -2.1794E-04 | 5.4699E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -4.6348E+00 | 6.4236E-01 |
| 9 | 6.4116E-01 | -8.029E-02 |
| 10 | 1.4145E-03 | -2.804E-05 |
| 11 | 2.6435E-05 | -6.7625E-07 |
| 12 | -4.8574E-06 | 1.5568E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.84 | mm | 0.0947 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -236.47 | mm | 1.89 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.5 | mm | 0.148 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.94 | mm | 0.232 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
