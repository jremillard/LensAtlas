# Zoom lens, embodiment 1

- lens: US5818646A/embodiment-1
- source: US5818646A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.92
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 4 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.92, with a half
field of 30.85 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.18 | 2.61 | 1.04 | 0.2 | 0.885863 |
| 2 | 4.94 | not given | not given | 2.1 | 0.69 | 0.57 | 0.66 | 0.9017229 |
| 3 | 10 | 2.92 | 3.4 | 2.64 | 0.15 | 1.04 | 0.2 | 0.908278 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.69 | 0.17 | 1.922862 / 20.9 | element 1 |
| 2 | 4.029 | 0.96 | 1.804 / 46.6 | element 2 |
| 3 | -14.339 | 0.04 | air |  |
| 4 | 3.086 | 0.47 | 1.834 / 37.2 | element 3 |
| 5 | 6.498 | d5 | air |  |
| 6 | 5.981 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 1.016 | 0.46 | air |  |
| 8 | -1.218 | 0.12 | 1.719995 / 50.3 | element 5 |
| 9 | 1.422 | 0.46 | 1.846659 / 23.8 | element 6 |
| 10 | -7.075 | d10 | air |  |
| 11 | 1.644 | 0.48 | 1.583126 / 59.4 | element 7, asphere |
| 12 | 73.171 | 0.24 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 1.627 | 0.12 | 1.922862 / 20.9 | element 8 |
| 15 | 0.947 | 0.6 | 1.6691 / 55.4 | element 9 |
| 16 | -4.871 | d16 | air | asphere |
| 17 | -9.1 | 0.12 | 1.693501 / 53.2 | element 10, asphere |
| 18 | 3.575 | 0.18 | air | asphere |
| 19 | infinity | 0.85 | 1.51633 / 64.2 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.45427 | 8.91569E-03 | -4.15132E-03 | 7.13161E-03 | -3.44434E-03 |
| 16 | -89.8929 | -2.02245E-02 | 9.71386E-02 | -1.70265E-01 | 1.40666E-01 |
| 17 | -80.5849 | 5.51375E-02 | 2.95819E-02 | 0 | 0 |
| 18 | -46.0478 | 1.59286E-01 | 6.72773E-02 | -1.81626E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.94 | mm | 0.0198 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table was read by an AI from the text of the patent and traced before it was taken.
