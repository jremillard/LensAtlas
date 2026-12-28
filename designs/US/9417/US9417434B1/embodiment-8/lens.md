# Miniature camera lens, 6 elements, 4.66 mm, f/2.05

- lens: US9417434B1/embodiment-8
- source: US9417434B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.66
- f_number: 2.05
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.66 mm at f/2.05, with a half field of 25.2 degrees.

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
- Half field: 25.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.949 | 0.799 | 1.535 / 56.3 | element 1, asphere |
| 2 | -20.772 | -0.039 | air | asphere |
| 3 | infinity | 0.298 | air | stop |
| 4 | 4.556 | 0.369 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.798 | 0.434 | air | asphere |
| 6 | 18.553 | 0.606 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.059 | 0.62 | air | asphere |
| 8 | -0.997 | 0.33 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.092 | 0.085 | air | asphere |
| 10 | 3.96 | 0.8 | 1.65 / 21.4 | element 5, asphere |
| 11 | 2.148 | 0.185 | air | asphere |
| 12 | -3.629 | 0.38 | 1.544 / 55.9 | element 6, asphere |
| 13 | -3.378 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.030968 | -4.635E-03 | -1.0394E-03 | -1.9233E-03 | -4.4167E-03 | 4.3445E-03 | -2.1142E-03 |
| 2 | -1 | -1.1412E-02 | 1.2379E-02 | -1.1489E-02 | -6.1174E-03 | 7.8028E-03 | -2.8363E-03 |
| 4 | -30.063 | -5.3353E-02 | 6.8438E-02 | -5.3124E-02 | 2.3581E-02 | -2.2589E-03 | -9.3142E-04 |
| 5 | -5.2376 | -3.5596E-03 | 4.9993E-02 | -1.2824E-02 | -1.952E-02 | 3.0118E-02 | -7.6784E-03 |
| 6 | -1 | -4.0653E-02 | 2.8047E-04 | 8.7258E-03 | -1.1017E-04 | -1.2327E-02 | 9.203E-03 |
| 7 | -6.9896 | -1.7857E-02 | -4.3382E-03 | 6.7166E-03 | -3.7016E-03 | -2.181E-03 | 1.1466E-03 |
| 8 | -3.9639 | 4.2721E-02 | -4.6185E-02 | 1.6987E-02 | -7.9894E-03 | 3.3719E-03 | -1.237E-03 |
| 9 | -4.3395 | 3.8342E-02 | -3.7278E-02 | 1.0144E-02 | -9.4406E-04 | 2.1342E-04 | -5.1595E-05 |
| 10 | -10.543 | -9.1584E-02 | 1.8251E-02 | -1.0416E-02 | 9.0438E-04 | 4.751E-04 | -7.963E-05 |
| 11 | -34.565 | -7.7817E-02 | 8.1848E-03 | 8.0418E-04 | -4.7424E-04 | 3.9577E-05 | 5.8836E-07 |
| 12 | -21.865 | -1.0305E-02 | 7.534E-03 | -8.5049E-04 | -2.3109E-06 | 8.8908E-06 | -4.7175E-07 |
| 13 | -90 | 6.0636E-02 | -1.9725E-02 | 2.6329E-03 | 1.4497E-06 | -3.5986E-05 | 2.9191E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.66 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.29 | mm | 0.0503 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 48.67 | mm | 0.389 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.75 | mm | 0.07 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 58.52 | mm | 0.468 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 47.856): very weak meniscus element (printed 48.67,
  calc 47.86); rounded table values.
