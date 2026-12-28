# Zoom lens, 11 elements, 1 to 4.5 mm, f/3.5 to 3.81

- lens: US8154801B2/embodiment-4
- source: US8154801B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 4.5
- f_number: 3.5 to 3.81
- half_field_deg: 34.16 to 7.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 11
elements and 4 aspheric surfaces. The focal length is 1 to 4.5 mm at f/3.5 to 3.81, with a half
field of 34.16 to 7.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 34.1605 | 0.143 | 1.955 | 0.826 | 0.239 | 0.128622 |
| 2 | 2.124 | 3.609 | 15.6 | 1.151 | 0.948 | 0.554 | 0.501 | 0.132672 |
| 3 | 4.5 | 3.812 | 7.326 | 1.876 | 0.222 | 0.317 | 0.748 | 0.125976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.22554 | 0.158735 | 1.94595 / 18 | element 1 |
| 2 | 4.80954 | 0.35169 | 1.6968 / 55.5 | element 2 |
| 3 | -35.31917 | 0.02381 | air |  |
| 4 | 3.10784 | 0.276445 | 1.883 / 40.8 | element 3 |
| 5 | 9.0305 | d5 | air |  |
| 6 | 75.93258 | 0.095241 | 1.90366 / 31.3 | element 4 |
| 7 | 1.2637 | 0.229365 | air |  |
| 8 | -1.86544 | 0.095853 | 1.83481 / 42.7 | element 5 |
| 9 | 1.6072 | 0.230113 | 1.94595 / 18 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.238102 | air | stop |
| 12 | 1.70215 | 0.285722 | 1.5247 / 56.2 | element 7, asphere |
| 13 | -5.22154 | d13 | air | asphere |
| 14 | 2.08834 | 0.095629 | 1.92286 / 20.9 | element 8 |
| 15 | 1.22931 | 0.29949 | 1.76802 / 49.2 | element 9 |
| 16 | -3.56426 | d16 | air | asphere |
| 17 | -15.28778 | 0.159054 | 1.58228 / 29.5 | element 10 |
| 18 | 1.01962 | 0.896031 | air |  |
| 19 | 2.66535 | 0.348081 | 1.5247 / 56.2 | element 11, asphere |
| 20 | -2.97199 | 0.238653 | air |  |
| 21 | infinity | 0.068256 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.238102 | air |  |
| 23 | infinity | 0.120638 | 1.55232 / 63.4 |  |
| 24 | infinity | 0.111114 | air |  |
| 25 | infinity | 0.079367 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.60838E-02 | 4.03442E-02 | 1.96911E-02 | 7.81497E-02 |
| 13 | 0 | 4.69514E-02 | 3.43842E-02 | 1.96911E-02 | -1.46431E-02 |
| 16 | 0 | 4.5066E-02 | 8.55803E-03 | -1.96911E-02 | 6.06103E-02 |
| 19 | 0 | -2.32031E-02 | 9.923E-03 | 1.96911E-02 | -2.45483E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.127 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 2.124 | mm | 0.0085 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.127 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 4.5 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.127 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
