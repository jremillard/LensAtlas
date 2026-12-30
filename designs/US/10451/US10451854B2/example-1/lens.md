# Projection lens with an image inside, 21 elements, 1 mm, f/2.01

- lens: US10451854B2/example-1
- source: US10451854B2
- example: Example 1, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.01
- half_field_deg: 66.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection-type display apparatus, and imaging apparatus". It has 21 elements with 6 aspheric
surfaces. The focal length is 1 mm at f/2.01, with a half field of 66.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.5341 | 0.7825 | 1.53158 / 55.08 | asphere |
| 2 | 46.563 | 1.3728 | air | asphere |
| 3 | 13.4671 | 0.5269 | 1.8061 / 40.93 |  |
| 4 | 6.0932 | 1.9186 | air |  |
| 5 | 16.1014 | 0.3851 | 1.90366 / 31.31 |  |
| 6 | 4.4519 | 2.7398 | air |  |
| 7 | -12.7527 | 0.2932 | 1.6779 / 55.34 |  |
| 8 | 9.1944 | 0.4059 | air |  |
| 9 | 9.143 | 0.7434 | 1.491 / 57.58 | asphere |
| 10 | 6.9267 | 5.1684 | air | asphere |
| 11 | -176.0312 | 1.271 | 1.7495 / 35.33 |  |
| 12 | -9.0854 | 0.0059 | air |  |
| 13 | 15.7232 | 0.7117 | 1.5927 / 35.31 |  |
| 14 | 75.8826 | 9.3562 | air |  |
| 15 | 32.5192 | 1.3986 | 1.437 / 95.10 |  |
| 16 | -9.8742 | 0.0504 | air |  |
| 17 | 20.654 | 1.9164 | 1.58913 / 61.13 |  |
| 18 | -6.9917 | 0.315 | 1.80518 / 25.46 |  |
| 19 | 5.9697 | 3.1861 | 1.497 / 81.61 |  |
| 20 | -10.3964 | 5.8531 | air |  |
| 21 | -5.0533 | 0.7825 | 1.491 / 57.58 | asphere |
| 22 | -3.9618 | 0.0585 | air | asphere |
| 23 | 13.8742 | 1.0082 | 1.80518 / 25.46 |  |
| 24 | 72.8413 | 9.7286 | air |  |
| 25 | -73.1289 | 1.2988 | 1.80518 / 25.46 |  |
| 26 | -14.1727 | 18.7107 | air |  |
| 27 | 85.1526 | 0.3119 | 1.8061 / 33.27 |  |
| 28 | 15.2489 | 0.7611 | air |  |
| 29 | -23.1418 | 0.6989 | 1.834 / 37.16 |  |
| 30 | -11.2386 | 0.2019 | air |  |
| 31 | 8.5165 | 1.3487 | 1.59282 / 68.62 |  |
| 32 | -74.3352 | 5.4735 | air |  |
| 33 | infinity | 3.2226 | air | stop |
| 34 | -5.6173 | 0.2099 | 1.76182 / 26.52 |  |
| 35 | 5.6674 | 1.2788 | 1.497 / 81.61 |  |
| 36 | -7.6484 | 0.006 | air |  |
| 37 | 15.393 | 0.79 | 1.497 / 81.61 |  |
| 38 | -14.6789 | 2.7502 | air |  |
| 39 | 111.5253 | 1.1007 | 1.89286 / 20.36 |  |
| 40 | -9.2637 | 3.5214 | air |  |
| 41 | infinity | 4.8908 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | 0.0033 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.62729602 | 4.78040058E-04 | 2.90392561E-03 | -8.59836663E-04 | 1.15950954E-04 | 3.01050271E-06 | -2.95628805E-06 | 1.9072093E-07 | 3.46843295E-08 | -4.46621896E-09 | -1.13222509E-10 | 3.71448978E-11 | -7.63596306E-13 | -1.08638235E-13 | 4.63008814E-15 |
| 2 | -16 | 1.48344442E-02 | -2.11538726E-02 | 2.16299369E-02 | -1.53953236E-02 | 7.6664269E-03 | -2.70972859E-03 | 6.93607366E-04 | -1.30181567E-04 | 1.79338303E-05 | -1.79221477E-06 | 1.26346526E-07 | -5.95293417E-09 | 1.68121971E-10 | -2.15136085E-12 |
| 9 | 0 | 0 | 5.86605504E-03 | 4.63046233E-04 | -7.40310926E-04 | 8.91452104E-05 | 1.27278478E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 5.93943661E-03 | -3.67555194E-04 | -3.85632484E-04 | 1.44490847E-05 | 7.58669238E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | -3.71211803 | -1.67694089E-02 | 2.16127853E-02 | -3.03592567E-03 | -9.10107684E-03 | 7.83388631E-03 | -2.82875871E-03 | 4.19914103E-04 | 2.18734134E-05 | -1.20602669E-05 | -1.01279594E-06 | 7.77098492E-07 | -1.18559877E-07 | 8.19144614E-09 | -2.4980441E-10 |
| 22 | -1.249254719 | -1.92363004E-02 | 3.06331387E-02 | -1.20877481E-02 | 2.16831346E-03 | 7.68536101E-05 | 2.76727229E-05 | -5.59898863E-05 | 9.03971139E-06 | 1.50077521E-06 | -2.55049769E-07 | -6.54162721E-08 | 5.06837466E-09 | 2.34973609E-09 | -2.56837999E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent places flat mirrors ("optical path bending means") between two of the lens groups. They
  are left out here; the two distances before and behind each mirror are added.
- Misprint corrected: A3 of surface 21 is printed as +1.67694089E-02. With the minus sign, as in the
  other two examples of the patent, the picture is sharp; with the printed sign it is not.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
