# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-5
- source: US12135408B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.87
- f_number: 11
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 1.87 mm at f/11, with a half field of 87.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.4368 | 0.9668 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.7253 | 1.199 | air | asphere |
| 3 | 1.986 | 0.4647 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.5632 | 0.5686 | air | asphere |
| 5 | infinity | 0.0559 | air | stop in the patent, stop |
| 6 | -34.934 | 1.0947 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.8994 | 0.4084 | air | 6 in the patent, asphere |
| 8 | 2.6873 | 0.912 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -90 | 0.4532 | air | 8 in the patent, asphere |
| 10 | -3.9711 | 0.65 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -5.2794 | 0.3328 | air | 10 in the patent, asphere |
| 12 | 1.5479 | 1.1393 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 2.314 | 0.5906 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.9445 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 87.9698 | 1.3244E-03 | -8.4748E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.0099 | 4.8378E-03 | -4.0617E-03 | 6.7462E-04 | -3.9563E-04 | 2.3919E-04 | -5.1832E-05 | 3.707E-06 |
| 3 | -1.519 | 7.9748E-03 | -2.8235E-02 | 7.1225E-03 | 0 | 0 | 0 | 0 |
| 4 | -0.357 | 6.1067E-02 | -1.7855E-01 | 9.0098E-01 | -2.5846E+00 | 4.3361E+00 | -3.8376E+00 | 1.4289E+00 |
| 6 | 10.2988 | 3.513E-02 | -7.6033E-01 | 5.1901E+00 | -1.9844E+01 | 4.2853E+01 | -4.8853E+01 | 2.2842E+01 |
| 7 | 0 | -1.0139E-01 | 7.218E-02 | -6.6468E-02 | 3.3191E-02 | -2.7271E-03 | -5.28E-03 | 1.4972E-03 |
| 8 | -10.5 | -2.1937E-02 | 9.2403E-03 | -7.1318E-03 | 3.5333E-03 | -7.3663E-04 | 4.9424E-05 | 1.2331E-06 |
| 9 | -99.99 | 2.1904E-02 | -5.1896E-02 | 3.1666E-02 | -1.2979E-02 | 3.6882E-03 | -5.9368E-04 | 3.9621E-05 |
| 10 | -48.0595 | 5.0548E-02 | -5.0213E-02 | 1.9444E-02 | -4.2808E-03 | 6.9443E-04 | -1.0762E-04 | 9.0469E-06 |
| 11 | 0 | -8.2343E-03 | 1.0764E-02 | -7.8021E-03 | 3.8916E-03 | -1.0467E-03 | 1.3573E-04 | -6.7597E-06 |
| 12 | -4.0337 | -5.3153E-03 | -3.8325E-03 | 1.888E-03 | -5.0345E-04 | 7.3771E-05 | -5.326E-06 | 1.4915E-07 |
| 13 | -0.5257 | -5.4109E-02 | 1.0305E-02 | -1.9057E-03 | 1.8091E-04 | -6.6794E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -36.65 | mm | 0.293 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 5.85 | mm | 0.0468 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -20.43 | mm | 0.163 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.92 | mm | 0.0474 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 4.96 | mm | 0.0397 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.85183). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
