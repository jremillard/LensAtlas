# Wide-angle lens, 6 elements, 2.95 mm, f/2.01

- lens: US10656383B2/embodiment-6
- source: US10656383B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.01
- half_field_deg: 46.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.95 mm at f/2.01, with a half field of 46.2 degrees.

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
- Half field: 46.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.095 | 0.349 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.681 | -0.01 | air | asphere |
| 3 | infinity | 0.055 | air | stop |
| 4 | 1.878 | 0.256 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.348 | 0.349 | air | asphere |
| 6 | 9.247 | 0.823 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.054 | 0.487 | air | asphere |
| 8 | -0.987 | 0.289 | 1.66 / 20.4 | element 4, asphere |
| 9 | -1.403 | 0.035 | air | asphere |
| 10 | 3.905 | 0.782 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.176 | 0.234 | air | asphere |
| 12 | 1.286 | 0.316 | 1.66 / 20.4 | element 6, asphere |
| 13 | 0.768 | 0.6 | air | asphere |
| 14 | infinity | 0.19 | 1.517 / 64.2 |  |
| 15 | infinity | 0.077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 2.5908E-02 | -9.3138E-02 | 1.7446E-01 | -2.3441E-01 | 1.5256E-01 | -4.1626E-02 | 0 |
| 2 | -50.25 | -1.7061E-01 | 5.1418E-01 | -1.0425E+00 | 1.1612E+00 | -6.899E-01 | 1.6668E-01 | 0 |
| 4 | -17.066 | 1.1259E-01 | -2.9362E-01 | 4.6667E-01 | -6.515E-01 | 5.0136E-01 | -1.8791E-01 | 0 |
| 5 | -5.2507 | -1.1722E-01 | 2.7563E-01 | -5.5868E-01 | 6.1177E-01 | -3.9111E-01 | 1.1293E-01 | 0 |
| 6 | -70.893 | -5.567E-02 | 1.3947E-01 | -5.9581E-01 | 1.2523E+00 | -1.5382E+00 | 9.5605E-01 | -2.2538E-01 |
| 7 | -3.5216 | -1.1111E-01 | 4.9309E-02 | -1.6368E-03 | -1.8071E-01 | 2.6712E-01 | -1.6684E-01 | 3.8323E-02 |
| 8 | -1.3755 | -1.6448E-01 | 9.8331E-01 | -1.7267E+00 | 1.6757E+00 | -9.2338E-01 | 2.7258E-01 | -3.3935E-02 |
| 9 | -2.617 | -1.5982E-01 | 4.8723E-01 | -6.0525E-01 | 4.1663E-01 | -1.502E-01 | 2.5625E-02 | -1.4907E-03 |
| 10 | 1.9571 | 1.0501E-01 | -1.7465E-01 | 1.0872E-01 | -5.0688E-02 | 1.5966E-02 | -2.9844E-03 | 2.4953E-04 |
| 11 | 4.4502 | 3.8399E-01 | -3.4344E-01 | 1.7244E-01 | -5.5839E-02 | 1.1245E-02 | -1.2679E-03 | 6.0681E-05 |
| 12 | -6.4935 | -3.5257E-02 | -1.5959E-02 | -2.1992E-03 | 4.5341E-03 | -1.246E-03 | 1.3857E-04 | -5.6616E-06 |
| 13 | -3.7719 | -5.9674E-02 | 6.9785E-03 | -2.2443E-04 | 2.3248E-05 | -4.2968E-09 | -1.2619E-06 | 1.0046E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.21 | mm | 0.0417 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.96 | mm | 0.0717 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
