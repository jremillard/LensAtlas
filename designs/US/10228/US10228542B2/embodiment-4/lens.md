# Infrared lens, 4 elements, 5.152 mm, f/2.4

- lens: US10228542B2/embodiment-4
- source: US10228542B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.152
- f_number: 2.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 5.152 mm at f/2.4, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3500 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.629 | 0.94 | 1.5364 / 56.000 | asphere |
| 3 | 3.798 | 0.212 | air | asphere |
| 4 | infinity | 0.202 | air | stop |
| 5 | 5.467 | 0.397 | 1.6291 / 21.500 | asphere |
| 6 | 4.624 | 0.739 | air | asphere |
| 7 | -3.342 | 0.673 | 1.6291 / 21.500 | asphere |
| 8 | -1.682 | 0.423 | air | asphere |
| 9 | -2.547 | 0.398 | 1.5364 / 56.000 | asphere |
| 10 | 6.097 | 1.04 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.075 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.041677 | -4.4462E-03 | 3.6939E-04 | -2.7547E-04 | -7.093E-04 | 4.0972E-04 |
| 3 | -11.787 | 1.7241E-02 | -1.2258E-02 | 1.4958E-03 | 6.4545E-03 | -3.6931E-03 |
| 5 | -73.391 | -1.4376E-02 | -5.4798E-02 | 9.8825E-03 | 3.6441E-02 | -2.1053E-02 |
| 6 | -13.302 | -2.7514E-02 | -1.2222E-02 | 1.3654E-02 | -7.9882E-03 | 1.4253E-02 |
| 7 | -16.471 | -8.1916E-02 | 2.2476E-03 | -1.9998E-02 | 9.3137E-03 | -8.9328E-03 |
| 8 | -0.8331 | 7.377E-02 | -3.3017E-02 | 1.1462E-02 | -1.9769E-03 | 4.5253E-06 |
| 9 | -14.832 | -1.7799E-02 | 5.7906E-03 | 3.9734E-04 | -3.2079E-04 | 3.1683E-05 |
| 10 | 4.638 | -5.0973E-02 | 8.7924E-03 | -1.74E-03 | 1.7056E-04 | -7.3552E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.152 | mm | 0.03091 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.544, 1.651), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5364 in place
  of 1.544, 1.6291 in place of 1.651. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
