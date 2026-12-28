# Miniature camera lens, 8 elements, 6.166 mm, f/2.8

- lens: US11892602B2/embodiment-1
- source: US11892602B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.166
- f_number: 2.8
- half_field_deg: 28.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 6.166 mm at f/2.8, with a
half field of 28.65 degrees.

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
- Half field: 28.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.45 | air | stop in the patent, stop |
| 2 | 1.528 | 0.713 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 11.855 | 0.03 | air | 2 in the patent, asphere |
| 4 | 6.237 | 0.24 | 1.6359 / 23.82 | 3 in the patent, element 2, asphere |
| 5 | 3.273 | 0.134 | air | 4 in the patent, asphere |
| 6 | 9.983 | 0.24 | 1.6501 / 21.44 | 5 in the patent, element 3, asphere |
| 7 | 9.027 | 0.158 | air | 6 in the patent, asphere |
| 8 | -6.337 | 0.408 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | -4.425 | 0.132 | air | 8 in the patent, asphere |
| 10 | -8.298 | 0.439 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 11.409 | 0.431 | air | 10 in the patent, asphere |
| 12 | 6.558 | 0.254 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 2.932 | 0.365 | air | 12 in the patent, asphere |
| 14 | -10.637 | 0.933 | 1.6153 / 25.94 | 13 in the patent, element 7, asphere |
| 15 | -5.749 | 0.03 | air | 14 in the patent, asphere |
| 16 | 3.498 | 0.536 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 2.642 | 0.2 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.839 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.044634 | 5.4574E-03 | -6.8226E-04 | 1.0344E-02 | -1.3228E-02 | 6.5075E-03 | -9.5307E-04 | -1.0313E-03 |
| 3 | 81.639 | -3.1819E-02 | 2.1921E-01 | -5.7538E-01 | 8.4835E-01 | -7.7168E-01 | 4.3568E-01 | -1.5493E-01 |
| 4 | 27.398 | -6.502E-02 | 2.3782E-01 | -5.8584E-01 | 8.6711E-01 | -7.5225E-01 | 3.7891E-01 | -1.032E-01 |
| 5 | -36.039 | 1.0157E-01 | -1.7742E-01 | 4.321E-01 | -9.6035E-01 | 1.6672E+00 | -1.8769E+00 | 1.2674E+00 |
| 6 | -29.087 | -2.0425E-02 | -6.1645E-02 | 2.2675E-01 | -4.3794E-01 | 5.3313E-01 | -3.7097E-01 | 1.2642E-01 |
| 7 | -99.9 | -2.1737E-02 | -7.0837E-02 | 3.2545E-01 | -6.541E-01 | 8.1172E-01 | -5.9331E-01 | 2.1523E-01 |
| 8 | 34.843 | -3.1477E-02 | -4.4822E-02 | 1.7981E-01 | -3.8338E-01 | 4.0436E-01 | -2.7791E-01 | 8.4515E-02 |
| 9 | 8.7494 | -1.8218E-02 | -8.8513E-02 | 1.93E-01 | -3.8509E-01 | 5.1276E-01 | -4.3477E-01 | 1.763E-01 |
| 10 | 72.318 | -6.1055E-02 | -1.079E-01 | 1.8496E-01 | -3.7291E-01 | 6.4669E-01 | -6.5934E-01 | 3.0032E-01 |
| 11 | -94.489 | -2.2942E-02 | -1.5627E-03 | 5.0702E-03 | 6.9121E-03 | 1.889E-02 | -2.9037E-02 | 1.0365E-02 |
| 12 | 22.944 | -2.6494E-01 | 1.6567E-01 | -1.3662E-01 | 2.3116E-01 | -4.1139E-01 | 4.8312E-01 | -3.3183E-01 |
| 13 | -23.59 | -1.3285E-01 | -1.123E-02 | 1.2189E-01 | -1.5912E-01 | 1.1798E-01 | -4.7218E-02 | 7.942E-03 |
| 14 | 29.195 | 5.3476E-02 | -1.0412E-01 | 8.8195E-02 | -5.7792E-02 | 3.166E-02 | -1.2591E-02 | 3.2148E-03 |
| 15 | -26.149 | -3.22E-02 | 1.8904E-02 | -2.834E-02 | 1.9172E-02 | -7.6535E-03 | 2.0606E-03 | -3.8128E-04 |
| 16 | -16.501 | -1.2667E-01 | 6.1899E-02 | -3.3648E-02 | 1.1555E-02 | -1.6953E-03 | -6.5788E-05 | 5.6341E-05 |
| 17 | -5.7442 | -1.0805E-01 | 5.617E-02 | -2.6071E-02 | 9.1702E-03 | -2.2916E-03 | 3.9233E-04 | -4.3573E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.1708E-03 | -1.0611E-03 |
| 3 | 3.19E-02 | -2.5643E-03 |
| 4 | 1.1951E-02 | -5.7584E-05 |
| 5 | -4.6603E-01 | 7.2027E-02 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 1.2143E-01 | -1.8612E-02 |
| 13 | 2.5635E-04 | -1.7943E-04 |
| 14 | -4.6244E-04 | 2.8309E-05 |
| 15 | 4.4051E-05 | -2.3263E-06 |
| 16 | -7.0655E-06 | 2.9724E-07 |
| 17 | 2.8177E-06 | -8.0522E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.166 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.65 deg | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
