# Infrared lens, 3 elements, 1.2 mm, f/2.65

- lens: US10768394B2/embodiment-1
- source: US10768394B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.2
- f_number: 2.65
- half_field_deg: 47.7
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 3
elements and 8 aspheric surfaces. The focal length is 1.2 mm at f/2.65, with a half field of 47.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.072 | air | stop |
| 2 | -0.638 | 0.18 | 1.642 / 36.9 | element 1, asphere |
| 3 | -0.768 | 0.02 | air | asphere |
| 4 | infinity | 0.52 | 1.535 / 56 | asphere |
| 5 | infinity | 0.204 | air | asphere |
| 6 | 1.353 | 0.83 | 1.535 / 56 | element 2, asphere |
| 7 | -0.593 | 0.311 | air | asphere |
| 8 | -0.312 | 0.527 | 1.634 / 20.4 | element 3, asphere |
| 9 | -0.457 | 0.3 | air | asphere |
| 10 | infinity | 0.11 | 1.508 / 64.2 |  |
| 11 | infinity | 0.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5934 | 2.0576E+00 | -1.9967E+01 | 3.2911E+02 | -2.3884E+03 | 0 | 0 | 0 |
| 3 | 0.63325 | 2.0685E+00 | -2.3657E+00 | -1.3088E+01 | 1.8912E+02 | 0 | 0 | 0 |
| 4 | 0 | -9.5333E-01 | -2.7144E+00 | 3.9972E+00 | -9.6471E+01 | 6.555E+02 | 0 | 0 |
| 5 | 0 | -2.318E+00 | 5.7458E+00 | -2.698E+01 | 9.2027E+01 | -1.9147E+02 | 1.6722E+02 | 0 |
| 6 | -14.508 | -6.7729E-01 | 3.4758E-02 | -4.5521E+00 | 1.0236E+01 | -3.3344E+00 | -2.4191E+00 | 0 |
| 7 | -0.94236 | 7.8335E-01 | -2.5546E+00 | 4.0701E+00 | -4.4452E+00 | 3.0431E+00 | -6.6135E-01 | 0 |
| 8 | -2.091 | -1.4826E-01 | -5.1964E-01 | 2.4971E+00 | -3.1848E+00 | 1.8624E+00 | -4.3592E-01 | 0 |
| 9 | -2.0867 | 5.5292E-02 | -3.3233E-01 | 5.3272E-01 | -3.1919E-01 | -1.1253E-01 | 2.2694E-01 | -7.4784E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.69 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.91 | mm | 0.00728 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated -12.8008): weak meniscus, rounding of radii gives
  -12.80 vs -12.69.
- **Doubtful value** `f_element3` (calculated 3.78112): thick steep meniscus, rounding of the
  printed radii gives 3.78 vs 3.74.
