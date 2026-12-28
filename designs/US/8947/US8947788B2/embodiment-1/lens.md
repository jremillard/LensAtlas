# Miniature camera lens, 7 elements, 4.1 mm, f/2

- lens: US8947788B2/embodiment-1
- source: US8947788B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.1 mm at f/2, with a half field of
41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7902 | 0.25 | 1.64 / 23.3 | element 1, asphere |
| 2 | 3.0266 | 0.263 | air | asphere |
| 3 | infinity | -0.164 | air | stop |
| 4 | 2.25353 | 0.518 | 1.544 / 55.9 | element 2, asphere |
| 5 | 19.5059 | 0.252 | air | asphere |
| 6 | 3.6125 | 0.347 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.42275 | 0.324 | air | asphere |
| 8 | 12.7567 | 0.687 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.157 | 0.239 | air | asphere |
| 10 | -1.1935 | 0.325 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.96146 | 0.04 | air | asphere |
| 12 | -29.2398 | 0.904 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.38373 | 0.12 | air | asphere |
| 14 | 5.7263 | 0.787 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.10693 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -9.79391 | -9.62346E-03 | 1.17735E-03 | -3.13554E-03 | 1.22476E-03 | 4.03615E-04 | 0 |
| 2 | -13.8249 | -2.47259E-02 | 1.11101E-02 | -7.61782E-03 | 4.48759E-03 | 1.39428E-03 | 0 |
| 4 | -5.08567 | -1.32963E-02 | 5.66935E-02 | -7.01354E-02 | 3.75293E-02 | 7.4385E-03 | -8.65285E-03 |
| 5 | -1 | -4.51199E-02 | 1.16181E-02 | 8.75234E-03 | -2.76377E-02 | 1.62663E-02 | -3.05263E-03 |
| 6 | -11.9248 | -1.09132E-01 | 7.18362E-02 | -8.03921E-02 | 4.48995E-02 | -9.55288E-03 | -4.3452E-03 |
| 7 | -2.90099 | -8.79236E-02 | 4.98763E-02 | -2.61518E-02 | 9.31836E-03 | -4.22028E-03 | 3.14527E-04 |
| 8 | -1 | -3.03992E-02 | -1.21714E-02 | 9.61434E-03 | -3.67113E-03 | -1.42105E-03 | 6.83756E-04 |
| 9 | -4.89645 | -1.36966E-02 | -2.73105E-02 | 5.51112E-03 | 5.25437E-04 | 2.2936E-04 | -4.59259E-06 |
| 10 | -1.57567 | 1.30143E-01 | -1.44369E-01 | 9.38999E-02 | -3.72021E-02 | 1.16608E-02 | -1.96321E-03 |
| 11 | -1.41741 | 4.18466E-02 | -4.44469E-02 | 2.77053E-02 | -9.83514E-03 | 2.53503E-03 | -3.0395E-04 |
| 12 | -1 | -4.92718E-02 | 2.66614E-02 | -6.87108E-03 | 7.77709E-04 | -6.17588E-06 | -5.34594E-06 |
| 13 | -4.6222 | -6.97143E-03 | -2.64015E-03 | 8.80797E-03 | -3.34439E-03 | 5.23018E-04 | -3.07705E-05 |
| 14 | -4.85293 | -5.14983E-02 | 7.02809E-03 | -4.86238E-04 | 2.53995E-05 | 3.74772E-06 | -4.98328E-07 |
| 15 | -4.73581 | -2.34065E-02 | 3.81829E-03 | -5.08531E-04 | 4.10183E-05 | -2.66767E-06 | 9.29312E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.92 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.97 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.71 | mm | 0.0457 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
