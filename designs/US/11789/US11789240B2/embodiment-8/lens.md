# Wide-angle lens, 7 elements, 1.03 mm, f/2

- lens: US11789240B2/embodiment-8
- source: US11789240B2
- example: Embodiment 8, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.03
- f_number: 2
- half_field_deg: 106
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.03 mm at f/2, with a half field of 106 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 106 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.641 | 1.659 | 1.804 / 46.5 | element 1 |
| 2 | 3.168 | 1.968 | air |  |
| 3 | -22.811 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.268 | 1.587 | air | asphere |
| 5 | 3.542 | 1.2 | 1.544 / 56.4 | element 3, asphere |
| 6 | 8.543 | 0.036 | air | asphere |
| 7 | 4.456 | 0.592 | 1.639 / 23.5 | element 4, asphere |
| 8 | -9.668 | 0.248 | air | asphere |
| 9 | infinity | 0.078 | air | stop |
| 10 | 6.001 | 1.129 | 1.697 / 55.46 | element 5 |
| 11 | -2.824 | 0.247 | air |  |
| 12 | -5.445 | 0.5 | 1.639 / 23.5 | element 6, asphere |
| 13 | 1.09 | 2.17 | 1.544 / 56.4 | element 7, asphere |
| 14 | -1.971 | 1.07 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.02948E-02 | -1.0114E-03 | 2.82136E-05 | 8.57444E-16 | 0 |
| 4 | -1.13571 | 5.66499E-02 | 1.84231E-03 | 3.99185E-02 | -2.56858E-02 | 9.68214E-03 |
| 5 | 0 | -2.18543E-02 | 5.16357E-03 | -3.88312E-04 | 0 | 0 |
| 6 | 0 | -6.48711E-02 | -8.4181E-03 | 3.26148E-03 | 0 | 0 |
| 7 | 0 | 3.04785E-02 | 1.99197E-02 | -6.50576E-03 | 0 | 0 |
| 8 | 0 | 9.05286E-02 | 3.48783E-02 | 4.33217E-03 | 0 | 0 |
| 12 | 0 | -3.32106E-02 | 4.95833E-02 | -4.63097E-02 | 2.53604E-02 | -5.68334E-03 |
| 13 | -3.67711 | 1.58393E-01 | -3.03404E-02 | -2.77646E-02 | 2.45247E-02 | -5.43979E-03 |
| 14 | -0.642125 | 3.25791E-02 | -8.99922E-03 | 4.06471E-03 | -7.04269E-04 | 4.21913E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03 | mm | 0.00412 | printed | table 15 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.702 | mm | 0.0456 | printed | table 15 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.189 | mm | 0.0175 | printed | table 15 in text.md |
| f_element3 | focal length of element 3 in air |  | 10.255 | mm | 0.082 | printed | table 15 in text.md |
| f_element4 | focal length of element 4 in air |  | 4.851 | mm | 0.0388 | printed | table 15 in text.md |
| f_element5 | focal length of element 5 in air |  | 2.908 | mm | 0.0233 | printed | table 15 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.38 | mm | 0.011 | printed | table 15 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.72 | mm | 0.0138 | printed | table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.145 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.117 mm behind the last surface; the
  table prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 1.5 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
