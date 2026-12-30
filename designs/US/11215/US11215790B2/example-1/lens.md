# Zoom lens, 11 elements, 1 to 3.354 mm, f/1.86 to 2.82

- lens: US11215790B2/example-1
- source: US11215790B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.354
- f_number: 1.86 to 2.82
- half_field_deg: 42.67 to 14.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 1 to
3.354 mm at f/1.86 to 2.82, with a half field of 42.67 to 14.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85737 | 42.6685 | 0.0477 | 1.9831 | 0.2116 | 0.5934 | 0.6042 |
| 2 | 1.89786 | 2.5538 | 25.6371 | 0.5288 | 0.8163 | 0.7499 | 0.7659 | 0.4874 |
| 3 | 3.35396 | 2.82081 | 14.52 | 1.5595 | 0.279 | 1.0551 | 0.7792 | 0.5562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3875 | 0.0883 | 1.94595 / 17.98 | element 1 |
| 2 | 2.5073 | 0.3917 | 1.804 / 46.6 | element 2 |
| 3 | 15.3256 | d3 | air |  |
| 4 | 10.4377 | 0.0883 | 1.77377 / 47.18 | element 3, asphere |
| 5 | 0.9368 | 0.5682 | air | asphere |
| 6 | -2.0103 | 0.0552 | 1.6968 / 55.52 | element 4 |
| 7 | 11.741 | 0.0165 | air |  |
| 8 | 2.8956 | 0.182 | 2.00272 / 19.32 | element 5 |
| 9 | 32.9378 | d9 | air |  |
| 10 | infinity | 0.1103 | air | stop |
| 11 | 1.428 | 0.342 | 1.7433 / 49.32 | element 6, asphere |
| 12 | -20.4848 | 0.2482 | air | asphere |
| 13 | 2.0754 | 0.0662 | 1.78472 / 25.64 | element 7 |
| 14 | 1.178 | 0.1048 | air |  |
| 15 | 2.0894 | 0.0662 | 1.84666 / 23.8 | element 8 |
| 16 | 1.1635 | 0.4082 | 1.59319 / 67.9 | element 9 |
| 17 | -2.2213 | 0.1324 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 11.8729 | 0.0552 | 1.58313 / 59.44 | element 10 |
| 20 | 1.4678 | d20 | air | asphere |
| 21 | 3.9352 | 0.342 | 1.7725 / 49.49 | element 11, asphere |
| 22 | -5.2116 | d22 | air |  |
| 23 | infinity | 0.0519 | 1.5168 / 63.88 |  |
| 24 | infinity | 0.1449 | air |  |
| 25 | infinity | 0.0772 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.0277E-02 | -1.3472E-03 | 1.8041E-03 | 0 |
| 5 | 0 | -3.5627E-02 | -3.9762E-02 | -2.8089E-03 | -1.0271E-01 |
| 11 | 0 | -2.2811E-02 | 2.6608E-03 | 0 | 0 |
| 12 | 0 | 5.4839E-02 | 1.6759E-03 | 0 | 0 |
| 20 | 0 | 5.4875E-02 | -3.4E-02 | -6.007E-03 | 0 |
| 21 | 0 | 1.6561E-02 | 4.9596E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.9752 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.6685 deg, position 1 | 0.767 | mm | 0.0153 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.89786 | mm | 0.00759 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.8584 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 3.35396 | mm | 0.0134 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.9272 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
