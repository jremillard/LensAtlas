# Zoom lens, 11 elements, 1 to 3.943 mm, f/1.87 to 2.85

- lens: US11215790B2/example-7
- source: US11215790B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.943
- f_number: 1.87 to 2.85
- half_field_deg: 43.3 to 12.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 8 aspheric surfaces. The focal length is 1 to
3.943 mm at f/1.87 to 2.85, with a half field of 43.3 to 12.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.86671 | 43.3018 | 0.0552 | 1.874 | 0.4644 | 0.5109 | 0.2363 |
| 2 | 1.98851 | 2.56554 | 24.5686 | 0.7859 | 0.7295 | 0.6498 | 0.4708 | 0.6697 |
| 3 | 3.94294 | 2.85296 | 12.3758 | 1.7626 | 0.221 | 1.0475 | 0.1933 | 1.2964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6173 | 0.1105 | 1.94595 / 17.98 | element 1 |
| 2 | 2.7628 | 0.4585 | 1.755 / 52.34 | element 2 |
| 3 | 54.6358 | d3 | air |  |
| 4 | 38.9382 | 0.0994 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 1.1252 | 0.5137 | air | asphere |
| 6 | -4.2898 | 0.0773 | 1.72916 / 54.61 | element 4 |
| 7 | 3.8889 | 0.011 | air |  |
| 8 | 2.1649 | 0.2209 | 1.94595 / 17.98 | element 5 |
| 9 | 9.5995 | d9 | air |  |
| 10 | infinity | 0.0552 | air | stop |
| 11 | 1.1867 | 0.3701 | 1.7433 / 49.32 | element 6, asphere |
| 12 | -7.3091 | 0.1105 | air | asphere |
| 13 | 2.7618 | 0.2486 | 1.48749 / 70.31 | element 7 |
| 14 | -2.6936 | 0.0552 | 1.80518 / 25.45 | element 8 |
| 15 | 1.2031 | 0.1657 | air |  |
| 16 | 3.9463 | 0.2541 | 1.62263 / 58.19 | element 9 |
| 17 | -5.2112 | 0 | air | asphere |
| 18 | infinity | d18 | air |  |
| 19 | 2.0922 | 0.3038 | 1.6935 / 53.22 | element 10, asphere |
| 20 | -5.2062 | d20 | air | asphere |
| 21 | -3.9412 | 0.0773 | 1.6968 / 55.48 | element 11, asphere |
| 22 | 5.1429 | d22 | air |  |
| 23 | infinity | 0.0519 | 1.5168 / 63.88 |  |
| 24 | infinity | 0.05 | air |  |
| 25 | infinity | 0.0773 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.9047E-03 | -3.5909E-03 | 3.1539E-03 | -1.524E-03 |
| 5 | -4.5417 | 3.9833E-01 | -3.1316E-01 | 3.5521E-01 | -1.4261E-01 |
| 11 | 0 | -1.3066E-02 | 6.191E-03 | 0 | 0 |
| 12 | 0 | 9.3778E-02 | -3.0825E-02 | 0 | 0 |
| 17 | 0 | -3.0383E-02 | 5.5197E-02 | 5.172E-01 | 0 |
| 19 | 0 | -5.6503E-02 | -1.3308E-01 | 1.4892E-01 | 0 |
| 20 | 0 | 2.2515E-02 | -2.585E-01 | 1.9342E-01 | 0 |
| 21 | 0 | 5.8433E-02 | -1.4607E-01 | 4.5339E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.335 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.3018 deg, position 1 | 0.767 | mm | 0.0153 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 1.98851 | mm | 0.00795 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.7684 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 3.94294 | mm | 0.0158 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.3951 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.471661),
  `bf_2` (calculated 0.905145), `bf_3` (calculated 1.53222). The patent means something else, or the
  number was misread.
