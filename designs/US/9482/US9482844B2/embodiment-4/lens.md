# Miniature camera lens, 5 elements, 3.54 mm, f/2.07

- lens: US9482844B2/embodiment-4
- source: US9482844B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.07
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.54 mm at f/2.07, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.379 | 0.578 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.884 | 0.056 | air | asphere |
| 4 | 7.11 | 0.21 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.484 | 0.362 | air | asphere |
| 6 | 11.995 | 0.221 | 1.639 / 23.5 | element 3, asphere |
| 7 | 9.244 | 0.269 | air | asphere |
| 8 | -4.442 | 0.634 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.152 | 0.647 | air | asphere |
| 10 | -5.231 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.703 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.7907 | 1.8401E-01 | -1.1637E-01 | 4.2093E-01 | -1.1588E+00 | 1.6321E+00 | -9.0736E-01 | 0 |
| 3 | -99 | -2.4812E-01 | 5.3488E-01 | 4.1687E-02 | -1.7963E+00 | 2.177E+00 | -9.448E-01 | 0 |
| 4 | -65.559 | -4.1922E-01 | 1.3387E+00 | -1.712E+00 | 7.2031E-01 | -6.5375E-02 | 0 | 0 |
| 5 | -11.867 | -1.2021E-01 | 7.8242E-01 | -9.6495E-01 | 5.09E-01 | 3.9254E-02 | 0 | 0 |
| 6 | -54.869 | -3.8487E-01 | 1.1435E-01 | -1.7623E-01 | 3.1621E-01 | -5.6217E-02 | 0 | 0 |
| 7 | -99 | -2.7814E-01 | 9.0689E-02 | -6.2309E-02 | 7.6525E-02 | 0 | 0 | 0 |
| 8 | 3.709 | -3.7294E-03 | 1.0888E-01 | -6.3506E-02 | 1.683E-02 | -2.0858E-03 | 0 | 0 |
| 9 | -2.6324 | -5.504E-02 | 2.2874E-02 | 1.0025E-01 | -7.4105E-02 | 2.0243E-02 | -2.2321E-03 | 5.1274E-05 |
| 10 | 3.4727 | -2.1252E-01 | 2.3571E-01 | -1.6415E-01 | 6.8454E-02 | -1.5894E-02 | 1.9128E-03 | -9.3461E-05 |
| 11 | -12.377 | -1.1298E-01 | 7.7403E-02 | -3.8424E-02 | 1.1383E-02 | -1.9876E-03 | 1.8852E-04 | -7.3872E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.08 | mm | 0.0486 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -65.12 | mm | 0.521 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.53 | mm | 0.00612 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.928502). The patent means something else, or the number was misread.
