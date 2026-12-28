# Infrared lens, 4 elements, 3.3 mm, f/1.33

- lens: US10302916B2/embodiment-5
- source: US10302916B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 1.33
- half_field_deg: 36.1
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.3 mm at f/1.33, with a half field of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.233 | air | stop |
| 2 | 2.412 | 0.639 | 1.619 / 23.5 | element 1, asphere |
| 3 | 6.71 | 0.539 | air | asphere |
| 4 | 4.338 | 0.29 | 1.536 / 55.9 | element 2, asphere |
| 5 | 5.732 | 0.681 | air | asphere |
| 6 | -0.929 | 0.459 | 1.619 / 23.5 | element 3, asphere |
| 7 | -1.109 | 0.035 | air | asphere |
| 8 | 1.322 | 0.734 | 1.619 / 23.5 | element 4, asphere |
| 9 | 1.559 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -16.997 | 1.1624E-01 | -9.0874E-02 | 2.59E-02 | 4.5859E-03 | -6.0325E-03 | 0 | 0 |
| 3 | 4.8746 | -4.1969E-02 | -1.9602E-03 | -2.4105E-02 | 1.2556E-02 | -2.9588E-03 | 0 | 0 |
| 4 | 6 | 8.7397E-02 | -4.2575E-01 | 4.5594E-01 | -3.727E-01 | 1.6576E-01 | -2.7609E-02 | 0 |
| 5 | -90 | 2.0985E-01 | -4.175E-01 | 3.3986E-01 | -1.6065E-01 | 1.8274E-02 | 1.2137E-02 | -3.105E-03 |
| 6 | -0.93842 | 4.2366E-01 | -5.4018E-01 | 4.2326E-01 | -1.7634E-01 | 3.8356E-02 | -2.6452E-03 | -2.9845E-04 |
| 7 | -0.59125 | 1.5695E-01 | -2.62E-01 | 4.0996E-01 | -4.0827E-01 | 2.3902E-01 | -6.8639E-02 | 7.5408E-03 |
| 8 | -4.2599 | -1.5673E-02 | -1.5778E-02 | 1.8289E-02 | -9.6557E-03 | 2.7672E-03 | -4.0577E-04 | 2.3531E-05 |
| 9 | -0.59633 | -1.6867E-01 | 8.0447E-02 | -3.9494E-02 | 1.2761E-02 | -2.551E-03 | 2.8521E-04 | -1.4025E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.76 | mm | 0.0461 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 31.02 | mm | 0.248 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -328.23 | mm | 2.63 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.44 | mm | 0.0515 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element3` (calculated -369.182): element 3 is a weak lens; its printed focal
  length is very sensitive to the rounding of radii, thickness and index (calculated -369.2, printed
  -328.23).
