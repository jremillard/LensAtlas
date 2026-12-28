# Infrared lens, 4 elements, 2.2 mm, f/2

- lens: US12271053B2/embodiment-7
- source: US12271053B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2
- half_field_deg: 75.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 4 aspheric surfaces. The focal
length is 2.2 mm at f/2, with a half field of 75.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.4819 | 0.58 | 1.787 / 46.6 | element 1 |
| 2 | 1.9868 | 2.62 | air |  |
| 3 | 3.036 | 1.388 | 1.787 / 46.6 | element 2 |
| 4 | -6.9092 | -0.038 | air |  |
| 5 | infinity | 0.796 | air | stop |
| 6 | -2.4598 | 1.074 | 1.656 / 18.4 | element 3, asphere |
| 7 | -2.1898 | 0.05 | air | asphere |
| 8 | 10.823 | 0.6 | 1.535 / 56 | element 4, asphere |
| 9 | 24.2594 | 2 | air | asphere |
| 10 | infinity | 0.7 | 1.508 / 64.2 |  |
| 11 | infinity | 0.479 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | -3.05638 | -4.56570428E-02 | 3.22066478E-02 | -5.67887654E-02 | 6.43182893E-02 | -3.44120941E-02 | 7.14294012E-03 |
| 7 | -5.04947 | -2.40658163E-02 | 7.60385784E-03 | -3.40526197E-03 | 2.64156225E-03 | -2.96319648E-04 | -3.99248264E-05 |
| 8 | -10.3016 | 1.67704309E-02 | -1.28353215E-02 | 3.02871736E-03 | 4.29961528E-04 | -1.80105307E-04 | 1.43363133E-05 |
| 9 | 63.2213 | -1.46648873E-02 | 6.59262729E-03 | -3.39775642E-03 | 1.0054222E-03 | -8.38712319E-05 | 1.31802517E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.8 | mm | 0.0944 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.95 | mm | 0.288 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
