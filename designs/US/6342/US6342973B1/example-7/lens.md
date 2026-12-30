# Zoom lens, 10 elements, 1 to 24.9113 mm, f/1.65 to 2.74

- lens: US6342973B1/example-7
- source: US6342973B1
- example: Numerical example 7, tables 20 to 22, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 24.9113
- f_number: 1.65 to 2.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 24.9113 mm at f/1.65 to 2.74. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 0.3162 | 11.0081 | 2.6712 | 2.2819 | 0.2999692 |
| 2 | 12.4771 | 2.03 | 9.2472 | 2.0772 | 1.5394 | 3.4015 | 0.2997673 |
| 3 | 24.9113 | 2.74 | 10.3843 | 0.94 | 3.1133 | 1.8534 | 0.2996867 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9159 | 0.4161 | 1.84666 / 23.8 | element 1 |
| 2 | 10.2832 | 1.8435 | 1.48749 / 70.4 | element 2 |
| 3 | -76.4666 | 0.0832 | air |  |
| 4 | 9.5273 | 1.1982 | 1.7725 / 49.6 | element 3 |
| 5 | 28.8296 | d5 | air |  |
| 6 | 19.2339 | 0.2497 | 1.834 / 37.3 | element 4 |
| 7 | 2.0061 | 1.2304 | air |  |
| 8 | -6.3905 | 0.2497 | 1.5168 / 64.2 | element 5 |
| 9 | 2.4675 | 0.7481 | 1.84666 / 23.8 | element 6 |
| 10 | 8.2039 | d10 | air |  |
| 11 | infinity | 0.5409 | air | stop |
| 12 | 5.9779 | 0.554 | 1.58313 / 59.5 | element 7, asphere |
| 13 | -40.9226 | d13 | air |  |
| 14 | 4.7468 | 0.5431 | 1.7725 / 49.6 | element 8 |
| 15 | 77.5906 | 0.7868 | 1.84666 / 23.8 | element 9 |
| 16 | 3.3962 | 1.0403 | 1.58313 / 59.5 | element 10 |
| 17 | -5.7463 | d17 | air | asphere |
| 18 | infinity | 0.9782 | 1.5168 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.4195E-03 | -2.3081E-04 | 4.8138E-05 | -1.7041E-06 |
| 17 | 0 | 6.803E-03 | -2.6445E-03 | 1.5822E-03 | -3.6792E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 7, tables 20 to 22, in text.md |
| f_2 | focal length | position 2 | 12.4771 | mm | 0.0499 | printed | Numerical example 7, tables 20 to 22, in text.md |
| f_3 | focal length | position 3 | 24.9113 | mm | 0.0996 | printed | Numerical example 7, tables 20 to 22, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide end.
- **Misprint corrected:** the text gives the second set of aspheric terms to surface 14. Used on
  surface 17, the last surface of the same group, they bring the axis rays together within 0.03 at
  all three positions; on surface 14 the rays miss each other by up to 0.9.
- The table was read by an AI from the text of the patent and traced before it was taken.
