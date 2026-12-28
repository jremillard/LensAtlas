# Infrared lens, 4 elements, 4.89 mm, f/2.5

- lens: US8891178B2/embodiment-5
- source: US8891178B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 2.5
- half_field_deg: 30.4
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.89 mm at f/2.5, with a half field of 30.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.8 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.2948 | 0.493 | 1.537 | element 1, asphere |
| 2 | -8.2323 | 0.15 | air | asphere |
| 3 | infinity | 0.279 | air | stop |
| 4 | -1.57954 | 1.199 | 1.537 | element 2, asphere |
| 5 | -11.4499 | 0.15 | air | asphere |
| 6 | 1.67947 | 2.489 | 1.537 | element 3, asphere |
| 7 | -1.83703 | 0.337 | air | asphere |
| 8 | -0.95864 | 0.903 | 1.622 | element 4, asphere |
| 9 | -1.9566 | 2 | air | asphere |
| 10 | infinity | 0.55 | 1.51 |  |
| 11 | infinity | 1.425 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 5.79512E-02 | 8.74987E-03 | -1.01548E-02 | 5.37865E-03 | 0 | 0 |
| 2 | -10 | 1.255E-01 | -2.21545E-02 | 1.38117E-02 | -1.51698E-03 | 0 | 0 |
| 4 | -3.63508 | 7.53775E-02 | -1.16018E-01 | 8.56097E-02 | -4.77544E-02 | 1.22686E-02 | -2.95524E-03 |
| 5 | -7.70917 | -1.33309E-02 | -2.5686E-02 | 9.41193E-03 | -1.91802E-03 | 8.09642E-05 | -2.0931E-05 |
| 6 | -2.58719 | -7.68805E-03 | 5.48246E-03 | -1.42556E-03 | 7.84866E-05 | 0 | 0 |
| 7 | -3.66408 | 1.07487E-02 | 2.44175E-03 | -8.92276E-04 | 7.64393E-05 | 0 | 0 |
| 8 | -2.01196 | 3.29011E-02 | -1.90408E-03 | 3.73289E-04 | -2.39258E-05 | 0 | 0 |
| 9 | -3.12498 | 2.75782E-02 | 1.37459E-03 | 2.47918E-05 | -2.37401E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.63 | mm | 0.037 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.68 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- Indices and focal lengths are for 800 nm; no Abbe numbers are printed.
