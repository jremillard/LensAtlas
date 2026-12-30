# Miniature camera lens, 5 elements, 6.9 mm, f/2.8

- lens: US12066747B2/lens-system-1000
- source: US12066747B2
- example: Lens system 1000, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.9
- f_number: 2.8
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Corephotonics Ltd. from the patent "Slim pop-out cameras and lenses for
such cameras". It has 5 elements and 10 aspheric surfaces. The focal length is 6.9 mm at f/2.8, with
a half field of 22 degrees.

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
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.466 | air | stop |
| 2 | 1.58 | 0.894 | 1.5345 / 57.095 | element 1, asphere |
| 3 | -11.2003 | 0.02 | air | asphere |
| 4 | 33.867 | 0.246 | 1.63549 / 23.91 | element 2, asphere |
| 5 | 3.2281 | 0.449 | air | asphere |
| 6 | -12.2843 | 0.29 | 1.5345 / 57.095 | element 3, asphere |
| 7 | 7.7138 | 2.02 | air | asphere |
| 8 | -2.3755 | 0.597 | 1.63549 / 23.91 | element 4, asphere |
| 9 | -1.8801 | 0.068 | air | asphere |
| 10 | -1.81 | 0.293 | 1.5345 / 57.095 | element 5, asphere |
| 11 | -5.2768 | 0.617 | air | asphere |
| 12 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.4668 | 7.9218E-03 | 2.3146E-02 | -3.3436E-02 | 2.365E-02 | -9.2437E-03 |
| 3 | -9.8525 | 2.0102E-02 | 2.0647E-04 | 7.4394E-03 | -1.7529E-02 | 4.5206E-03 |
| 4 | 10.7569 | -1.9248E-03 | 8.6003E-02 | 1.1676E-02 | -4.0607E-02 | 1.3545E-02 |
| 5 | 1.4395 | 5.1029E-03 | 2.4578E-01 | -1.7734E-01 | 2.9848E-01 | -1.332E-01 |
| 6 | 0 | 2.1629E-01 | 4.0134E-02 | 1.3615E-02 | 2.5914E-03 | -1.2292E-02 |
| 7 | -9.8953 | 2.3297E-01 | 8.2917E-02 | -1.2725E-01 | 1.5691E-01 | -5.9624E-02 |
| 8 | 0.9938 | -1.3522E-02 | -7.0395E-03 | 1.4569E-02 | -1.5336E-02 | 4.3707E-03 |
| 9 | -6.8097 | -1.0654E-01 | 1.2933E-02 | 2.9548E-04 | -1.8317E-03 | 5.0111E-04 |
| 10 | -7.3161 | -1.8636E-01 | 8.3105E-02 | -1.8632E-02 | 2.4012E-03 | -1.2816E-04 |
| 11 | 0 | -1.1927E-01 | 7.0245E-02 | -2.0735E-02 | 2.6418E-03 | -1.1576E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9 | mm | 0.051 | printed | lens table of Lens system 1000 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.645 | mm | 0.0212 | printed | lens table of Lens system 1000 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.578 | mm | 0.0446 | printed | lens table of Lens system 1000 in text.md |
| f_element3 | focal length of element 3 in air |  | -8.784 | mm | 0.0703 | printed | lens table of Lens system 1000 in text.md |
| f_element4 | focal length of element 4 in air |  | 9.55 | mm | 0.0764 | printed | lens table of Lens system 1000 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.29 | mm | 0.0423 | printed | lens table of Lens system 1000 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -5.63247), `f_element4` (calculated 9.66208). The patent means something else, or the number was
  misread.
