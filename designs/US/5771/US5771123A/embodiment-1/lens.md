# Zoom lens, embodiment 1

- lens: US5771123A/embodiment-1
- source: US5771123A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.1
- f_number: 1.65 to 2.69
- half_field_deg: 29.95 to 2.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having image stabilizing function".
It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 16.1 mm at f/1.65 to 2.69, with
a half field of 29.95 to 2.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.95 | 0.21 | 5.6 | 2.17 | 1.210736 |
| 2 | 5.98 | not given | not given | 4.36 | 1.45 | 0.95 | 2.425483 |
| 3 | 16.1 | 2.69 | 2.05 | 5.53 | 0.28 | 2.17 | 1.20351 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.64 | 0.31 | 1.84666 / 23.8 | element 1 |
| 2 | 5.831 | 1.2 | 1.603112 / 60.7 | element 2 |
| 3 | -544.722 | 0.05 | air |  |
| 4 | 5.611 | 0.75 | 1.696797 / 55.5 | element 3 |
| 5 | 15.848 | d5 | air |  |
| 6 | 12 | 0.14 | 1.772499 / 49.6 | element 4 |
| 7 | 1.259 | 0.59 | air |  |
| 8 | -3.16 | 0.14 | 1.696797 / 55.5 | element 5 |
| 9 | 3.752 | 0.18 | air |  |
| 10 | 2.989 | 0.38 | 1.84666 / 23.8 | element 6 |
| 11 | 23.084 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 4.792 | 0.99 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -2.281 | 0.14 | 1.834 / 37.2 | element 8 |
| 15 | -4.261 | 0.12 | air |  |
| 16 | infinity | 0.19 | 1.523 / 58.6 | element 9 |
| 17 | infinity | 0.71 | 1.4165 / 52.2 | element 10 |
| 18 | infinity | 0.19 | 1.523 / 58.6 | element 11 |
| 19 | infinity | d19 | air |  |
| 20 | 2.917 | 0.14 | 1.805181 / 25.4 | element 12 |
| 21 | 1.626 | 0.81 | 1.583126 / 59.4 | element 13 |
| 22 | -7.491 | 0.71 | air | asphere |
| 23 | infinity | 0.82 | 1.51633 / 64.2 | glass block |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.28284 | 1.12399E-03 | -6.24228E-04 | 4.22206E-04 | -5.08736E-05 |
| 22 | 24.3818 | 1.04644E-02 | 2.24937E-03 | 1.53363E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 5.98 | mm | 0.0239 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end. The three plane plates behind the
  stop are the variable-angle prism that steadies the picture; it is drawn with parallel faces.
- The table prints k = -24.3818 for R22. With +24.3818 the light at all positions meets within
  0.008, with the printed sign only within 0.19, so the plus sign is used. The similar example 4 has
  a plus sign there.
- The table was read by an AI from the text of the patent and traced before it was taken.
