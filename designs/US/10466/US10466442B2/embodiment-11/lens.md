# Infrared lens, 4 elements, 3.51 mm, f/2.27

- lens: US10466442B2/embodiment-11
- source: US10466442B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.51
- f_number: 2.27
- half_field_deg: 10.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length
is 3.51 mm at f/2.27, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 780 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop |
| 2 | infinity | 0.338 | 1.451 / 67.8 |  |
| 3 | infinity | 0.02 | air |  |
| 4 | infinity | 0.429 | 1.508 / 64.2 |  |
| 5 | infinity | 0.104 | air |  |
| 6 | 2.47 | 0.78 | 1.966 / 25.5 | element 1 |
| 7 | 8.444 | 0.039 | air |  |
| 8 | 0.893 | 0.462 | 1.634 / 20.4 | element 2, asphere |
| 9 | 0.724 | 0.71 | air | asphere |
| 10 | -1.442 | 0.26 | 1.634 / 20.4 | element 3, asphere |
| 11 | -2.525 | 0.41 | air | asphere |
| 12 | -1.396 | 0.59 | 1.634 / 20.4 | element 4, asphere |
| 13 | -0.888 | 0.26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.74042 | 8.8605E-02 | 5.1599E-02 | -4.1526E-02 | 1.2006E-01 | -1.9812E-01 |
| 9 | -1.2715 | 2.7277E-01 | -5.1685E-01 | 2.0548E+00 | -1.0372E+01 | 1.0396E+01 |
| 10 | 1.756 | 3.6057E-01 | -1.1735E+00 | 1.0126E+01 | -8.3069E+01 | 1.4602E+02 |
| 11 | -99 | 2.0717E-01 | 5.3062E+00 | -1.4663E+01 | 3.3331E+01 | -2.6725E+01 |
| 12 | -0.15505 | 2.0516E-01 | 5.4615E-01 | 2.3283E-01 | -5.9584E-01 | 1.1704E-02 |
| 13 | -0.61244 | -2.984E-02 | -4.7154E-01 | 2.097E+00 | -4.135E+00 | 3.0392E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 105.72 | mm | 0.846 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element2` (calculated 99.4093): very weak meniscus; its focal length is very
  sensitive to the rounding of the data (calculated 99.41, printed 105.72).
