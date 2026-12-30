# Miniature camera lens, 5 elements, 7 mm, f/2.86

- lens: US9402032B2/embodiment-200
- source: US9402032B2
- example: Embodiment 200, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 2.86
- half_field_deg: 21.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Corephotonics Ltd. from the patent "Miniature telephoto lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 7 mm at f/2.86, with a half field of
21.74 degrees.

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
- Half field: 21.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.592 | air |  |
| 2 | 1.5457 | 0.898 | 1.53463 / 56.18 | element 1, asphere |
| 3 | -127.7249 | 0.129 | air | asphere |
| 4 | 6.6065 | 0.251 | 1.91266 / 20.65 | element 2, asphere |
| 5 | 2.809 | 0.443 | air | asphere |
| 6 | 9.6183 | 0.293 | 1.53463 / 56.18 | element 3, asphere |
| 7 | 3.4694 | 1.766 | air | asphere |
| 8 | -2.6432 | 0.696 | 1.632445 / 23.35 | element 4, asphere |
| 9 | -1.8663 | 0.106 | air | asphere |
| 10 | -1.4933 | 0.33 | 1.53463 / 56.18 | element 5, asphere |
| 11 | -4.1588 | 0.649 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 13 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.7367E-03 | 2.8779E-04 | -4.3661E-03 | 3.0069E-03 | -1.2282E-03 |
| 3 | -10.0119 | 4.079E-02 | -1.8379E-02 | 2.2562E-02 | -1.7706E-02 | 4.964E-03 |
| 4 | 10.022 | 4.6151E-02 | 5.832E-02 | -2.0919E-02 | -1.2846E-02 | 8.8283E-03 |
| 5 | 7.2902 | 3.6028E-02 | 1.1436E-01 | -1.9022E-02 | 4.7992E-03 | -3.4079E-03 |
| 6 | 0 | 1.6639E-01 | 5.6754E-02 | -1.2238E-02 | -1.8648E-02 | 1.9292E-02 |
| 7 | 8.1261 | 1.5353E-01 | 8.1427E-02 | -1.5773E-01 | 1.5303E-01 | -4.6064E-02 |
| 8 | 0 | -3.2628E-02 | 1.9535E-02 | -1.6716E-02 | -2.0132E-03 | 2.0112E-03 |
| 9 | 0 | 1.5173E-02 | -1.2252E-02 | 3.3611E-03 | -2.5303E-03 | 8.4038E-04 |
| 10 | -4.7688 | -1.4736E-01 | 7.6335E-02 | -2.5539E-02 | 5.5897E-03 | -5.029E-04 |
| 11 | 0 | -8.3741E-02 | 4.266E-02 | -8.4866E-03 | 1.2183E-04 | 7.2785E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 200 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.851 | mm | 0.0228 | printed | lens table of Embodiment 200 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.468 | mm | 0.0437 | printed | lens table of Embodiment 200 in text.md |
| f_element3 | focal length of element 3 in air |  | -10.279 | mm | 0.0822 | printed | lens table of Embodiment 200 in text.md |
| f_element4 | focal length of element 4 in air |  | 7.368 | mm | 0.0589 | printed | lens table of Embodiment 200 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.536 | mm | 0.0363 | printed | lens table of Embodiment 200 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -5.52884), `f_element4` (calculated 7.45299). The patent means something else, or the number was
  misread.
