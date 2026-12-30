# Zoom lens, embodiment 4

- lens: US5818646A/embodiment-4
- source: US5818646A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.99
- f_number: 1.85 to 2.86
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 4 aspheric surfaces. The focal length is 1 to 9.99 mm at f/1.85 to 2.86, with a half
field of 30.85 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.46 | 0.75 | 0.17 | 0.7794769 |
| 2 | 3.04 | not given | not given | 1.59 | 1.04 | 0.41 | 0.52 | 0.7733845 |
| 3 | 9.99 | 2.86 | 3.4 | 2.53 | 0.1 | 0.76 | 0.17 | 0.8008923 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.939 | 0.17 | 1.846659 / 23.8 | element 1 |
| 2 | 3.198 | 1.12 | 1.772499 / 49.6 | element 2 |
| 3 | -34.756 | 0.04 | air |  |
| 4 | 3.098 | 0.54 | 1.834 / 37.2 | element 3 |
| 5 | 7.669 | d5 | air |  |
| 6 | 7.434 | 0.12 | 1.77249 / 49.6 | element 4 |
| 7 | 0.938 | 0.41 | air |  |
| 8 | -1.654 | 0.12 | 1.696797 / 55.5 | element 5 |
| 9 | 2.011 | 0.21 | air |  |
| 10 | 2.401 | 0.28 | 1.846659 / 23.8 | element 6 |
| 11 | 18.973 | d11 | air |  |
| 12 | 1.54 | 0.54 | 1.583126 / 59.4 | element 7, asphere |
| 13 | 106.655 | 0.17 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1.628 | 0.12 | 1.922862 / 20.9 | element 8 |
| 16 | 0.949 | 0 | air |  |
| 17 | 0.958 | 0.76 | 1.6691 / 55.4 | element 9, asphere |
| 18 | -3.722 | d18 | air | asphere |
| 19 | -4.758 | 0.12 | 1.6691 / 55.4 | element 10 |
| 20 | 3.071 | 0.18 | air | asphere |
| 21 | infinity | 0.85 | 1.51633 / 64.2 | glass block |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.27736 | 9.21876E-03 | 1.00869E-03 | 0 |
| 17 | 0.0428007 | -2.40038E-02 | 1.08291E-02 | 0 |
| 18 | -35.7091 | -1.56404E-03 | 6.45822E-02 | 0 |
| 20 | -62.8598 | 1.76148E-01 | -1.28981E-01 | -1.22038E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.04 | mm | 0.0122 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 9.99 | mm | 0.04 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table was read by an AI from the text of the patent and traced before it was taken.
