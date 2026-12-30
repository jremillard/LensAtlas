# Zoom lens, 10 elements, 1 to 2.23 mm, f/1.85 to 2.81

- lens: US10551601B2/example-7
- source: US10551601B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.23
- f_number: 1.85 to 2.81
- half_field_deg: 41.6 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and a manufacturing
method of the zoom lens". It has 10 elements and 8 aspheric surfaces. The focal length is 1 to 2.23
mm at f/1.85 to 2.81, with a half field of 41.6 to 22.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 41.6 | 2.70737 | 0.08955 | 0.46196 | 0.83986 |
| 2 | 1.46 | 2.4 | 33.7 | 1.47742 | 0.44531 | 0.53835 | 0.77842 |
| 3 | 2.23 | 2.81 | 22.1 | 0.46339 | 1.01706 | 0.47206 | 0.84998 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0842 | 0.0895 | 1.6968 / 55.46 | element 1, asphere |
| 2 | 0.8578 | 0.6965 | air | asphere |
| 3 | -3.2981 | 0.0895 | 1.59201 / 67.02 | element 2, asphere |
| 4 | 67.1703 | 0.0253 | air | asphere |
| 5 | 2.3534 | 0.2184 | 1.92286 / 20.88 | element 3 |
| 6 | 3.8951 | d6 | air |  |
| 7 | infinity | 0.056 | air | stop |
| 8 | 1.4438 | 0.4477 | 1.7725 / 49.5 | element 4, asphere |
| 9 | -6.4742 | 0.0728 | air | asphere |
| 10 | 2.2805 | 0.263 | 1.49782 / 82.57 | element 5 |
| 11 | -8.3399 | 0.0672 | 1.72825 / 28.38 | element 6 |
| 12 | 1.0551 | 0.2864 | air |  |
| 13 | 2.6228 | 0.3685 | 1.49782 / 82.57 | element 7 |
| 14 | -1.967 | d14 | air |  |
| 15 | 5.1461 | 0.1254 | 1.83481 / 42.73 | element 8 |
| 16 | 7.0228 | 0.0672 | 1.7433 / 49.32 | element 9 |
| 17 | 1.3713 | d17 | air | asphere |
| 18 | 3.5373 | 0.2988 | 1.8208 / 42.71 | element 10, asphere |
| 19 | -7.3787 | d19 | air |  |
| 20 | infinity | 0.0526 | 1.5168 / 63.88 |  |
| 21 | infinity | 0.0168 | air |  |
| 22 | infinity | 0.0784 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.1567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.38024E-01 | 6.05393E-02 | -1.61893E-02 | 0 |
| 2 | -0.5047 | -1.16727E-01 | -2.94793E-02 | 1.54379E-02 | -2.27592E-02 |
| 3 | 0 | -9.0641E-03 | -6.32774E-02 | 7.07144E-02 | 0 |
| 4 | 0 | -2.6098E-02 | -4.23139E-02 | 8.783E-02 | -2.67685E-02 |
| 8 | 0 | -3.18339E-02 | 3.0804E-03 | 5.07463E-03 | -3.24715E-03 |
| 9 | 0 | 4.26824E-02 | 5.47004E-03 | 0 | 0 |
| 17 | 0 | 2.83947E-02 | 2.97098E-02 | -8.57895E-02 | 0 |
| 18 | 0 | 1.50043E-02 | 2.20033E-02 | -9.59971E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 0.772 | mm | 0.0154 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 1.46 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.04 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 2.23 | mm | 0.00892 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.11 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
