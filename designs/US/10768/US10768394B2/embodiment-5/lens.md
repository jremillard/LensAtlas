# Infrared lens, 4 elements, 1.7 mm, f/2.7

- lens: US10768394B2/embodiment-5
- source: US10768394B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.7
- f_number: 2.7
- half_field_deg: 41.4
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.7 mm at f/2.7, with a half field of 41.4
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.771 | 0.12 | 1.536 / 56.1 | element 1, asphere |
| 2 | -0.825 | -0.056 | air | asphere |
| 3 | infinity | 0.316 | air | stop |
| 4 | 10.82 | 0.495 | 1.535 / 56 | element 2, asphere |
| 5 | 7.766 | 0.351 | air | asphere |
| 6 | 1.585 | 0.897 | 1.535 / 56 | element 3, asphere |
| 7 | -0.875 | 0.563 | air | asphere |
| 8 | -0.395 | 0.659 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.523 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5177 | 2.4095E-01 | -1.8414E-01 | 2.184E+00 | -5.7365E+00 | 0 | 0 | 0 |
| 2 | 1.6628 | 7.5995E-01 | 2.8482E+00 | -1.1923E+01 | 7.0186E+01 | 0 | 0 | 0 |
| 4 | 68.668 | -7.5576E-01 | 4.2595E-01 | -1.5681E+00 | -1.0346E+01 | 2.6924E+01 | 0 | 0 |
| 5 | 54.22 | -1.0648E+00 | 1.3593E+00 | -5.8229E+00 | 1.6048E+01 | -2.631E+01 | 1.7342E+01 | 0 |
| 6 | -3.8643 | -2.8901E-01 | -2.6326E-01 | 1.0344E+00 | -4.1468E+00 | 5.6967E+00 | -2.3759E+00 | 0 |
| 7 | -0.86129 | 3.1314E-01 | -7.4667E-01 | 1.2241E+00 | -1.788E+00 | 1.4349E+00 | -4.0608E-01 | 0 |
| 8 | -1.997 | -1.3272E-01 | 2.8005E-02 | 1.636E-01 | -5.0256E-02 | -3.6392E-02 | 1.528E-02 | 0 |
| 9 | -2.002 | 1.5638E-01 | -5.2412E-01 | 7.1035E-01 | -5.3613E-01 | 2.2361E-01 | -4.5118E-02 | 3.0422E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -105.57 | mm | 0.845 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -54.5 | mm | 0.436 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated -97.8727): nearly afocal meniscus, radius rounding
  (-97.9 vs -105.57).
