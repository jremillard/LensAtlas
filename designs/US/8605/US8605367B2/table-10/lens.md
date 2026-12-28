# Miniature camera lens, 5 elements, 1.93 mm, f/2.4

- lens: US8605367B2/table-10
- source: US8605367B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.93
- f_number: 2.4
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for imaging
pickup". It has 5 elements and 10 aspheric surfaces. The focal length is 1.93 mm at f/2.4, with a
half field of 33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 0.78578 | 0.301 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.58943 | 0.092 | air | asphere |
| 4 | 3.8762 | 0.203 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.66789 | 0.039 | air | asphere |
| 6 | 1.80062 | 0.206 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.39362 | 0.128 | air | asphere |
| 8 | -62.0572 | 0.351 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.61716 | 0.114 | air | asphere |
| 10 | 5.7666 | 0.214 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.56881 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.646461 | 1.17162E-01 | -5.98032E-01 | 4.77091E+00 | -3.21356E+01 | -2.0625E+01 | 0 | 0 |
| 3 | -84.3147 | -3.37901E-01 | -5.9661E+00 | 1.87412E+01 | -8.19101E+01 | 1.58248E+02 | 0 | 0 |
| 4 | -86.6712 | -1.04759E+00 | -4.65008E+00 | 9.25331E+00 | 1.83967E+01 | 7.40872E+01 | 0 | 0 |
| 5 | 4.97641 | 2.62964E-02 | -2.76991E+00 | 1.2986E+01 | 0 | 0 | 0 | 0 |
| 6 | 2.71397 | 4.11669E-02 | -6.04591E-01 | 2.81269E+00 | 1.21124E+00 | -1.40591E+01 | 0 | 0 |
| 7 | -2.17672 | -1.71178E-01 | -1.59963E-02 | 5.29433E-01 | 4.80605E-01 | 1.8936E-01 | 0 | 0 |
| 8 | -55.0064 | 1.73077E-01 | -2.01715E-01 | 4.01878E+01 | -3.92394E+02 | 1.70888E+03 | -3.77429E+03 | 3.30814E+03 |
| 9 | -4.19553 | -2.76648E-01 | 1.03614E+00 | 1.79865E+01 | -4.67154E+01 | -3.10759E+01 | 1.78803E+02 | -1.34945E+02 |
| 10 | -87.906 | -1.98911E+00 | 7.8135E+00 | -1.80231E+01 | 2.79329E+01 | -2.76115E+01 | 1.54542E+01 | -3.7546E+00 |
| 11 | -6.07588 | -1.22683E+00 | 3.76999E+00 | -8.60952E+00 | 1.28219E+01 | -1.20815E+01 | 6.48214E+00 | -1.48589E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.93 | mm | 0.00772 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.96 | mm | 0.0157 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.79 | mm | 0.0383 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.1 | mm | 0.0968 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
