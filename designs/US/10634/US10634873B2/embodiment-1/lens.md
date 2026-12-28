# Infrared lens, 4 elements, 2.4 mm, f/1.48

- lens: US10634873B2/embodiment-1
- source: US10634873B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.4
- f_number: 1.48
- half_field_deg: 43.2
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 2.4 mm at f/1.48, with a half field of 43.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.281 | air | stop |
| 2 | 1.274 | 0.453 | 1.594 / 26 | element 1, asphere |
| 3 | 3.048 | 0.394 | air | asphere |
| 4 | -16.319 | 0.328 | 1.634 / 20.4 | element 2, asphere |
| 5 | -23.157 | 0.238 | air | asphere |
| 6 | -1.035 | 0.37 | 1.634 / 20.4 | element 3, asphere |
| 7 | -0.801 | 0.022 | air | asphere |
| 8 | 1.362 | 0.453 | 1.634 / 20.4 | element 4, asphere |
| 9 | 0.941 | 0.5 | air | asphere |
| 10 | infinity | 0.145 | 1.508 / 64.2 |  |
| 11 | infinity | 0.492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3621 | 5.29E-02 | 1.9592E-01 | -7.904E-02 | -1.4209E+00 | 3.3859E+00 | -2.4674E+00 | 0 |
| 3 | 9.8527 | -5.1945E-02 | -1.859E-01 | 7.7172E-01 | -3.5484E+00 | 6.3995E+00 | -6.2229E+00 | 2.3645E+00 |
| 4 | -62.427 | -3.6923E-01 | 7.1742E-01 | -7.1766E+00 | 3.1299E+01 | -8.008E+01 | 1.0372E+02 | -5.0614E+01 |
| 5 | 10.348 | -3.4642E-01 | 1.129E+00 | -6.308E+00 | 1.8207E+01 | -2.8507E+01 | 2.197E+01 | -5.7753E+00 |
| 6 | 0.18953 | 2.3972E-01 | 6.0228E-01 | -7.3869E+00 | 2.7483E+01 | -4.454E+01 | 3.395E+01 | -9.725E+00 |
| 7 | -7.3447 | -1.4078E+00 | 5.0381E+00 | -1.4183E+01 | 2.5531E+01 | -2.5622E+01 | 1.3254E+01 | -2.7856E+00 |
| 8 | -0.68788 | -5.5202E-01 | 5.5329E-01 | -4.2818E-01 | 2.1197E-01 | -6.1912E-02 | 9.7621E-03 | -6.4485E-04 |
| 9 | -4.8628 | -2.6074E-01 | 2.6091E-01 | -1.9719E-01 | 9.3754E-02 | -2.7309E-02 | 4.4423E-03 | -3.051E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -88.86 | mm | 0.711 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.24 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
