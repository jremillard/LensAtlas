# Zoom lens, 3 elements, 1.77 to 4.36 mm, f/2.86 to 4.26

- lens: US7072121B2/embodiment-4
- source: US7072121B2
- example: Embodiment 4, tables 7 and 8 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.77 to 4.36
- f_number: 2.86 to 4.26
- half_field_deg: 38.185 to 16.42
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Samsung Techwin for phones, from the patent "Zoom lens". It has only three
lenses, all of plastic with aspheric faces, and each of them moves by itself.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 1.77 | 2.86 | 38.185 | 4.685 | 0.447 | 0.787 | 0.431097 |
| 2 | 2.47 | 3.32 | 28.095 | 3.239 | 0.451 | 1.276 | 0.431097 |
| 3 | 4.36 | 4.26 | 16.42 | 1.4 | 0.59 | 2.097 | 0.431097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.076 | 0.45 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 1.573 | d2 | air | asphere |
| 3 | 1.41 | 0.95 | 1.5247 / 56.2 | stop, asphere |
| 4 | -1.915 | d4 | air | asphere |
| 5 | -2.327 | 0.4 | 1.607 / 27 | element 3, asphere |
| 6 | 4.631 | d6 | air | asphere |
| 7 | infinity | 0.55 | 1.517 / 64.2 | cover glass |
| 8 | infinity | 0.4 | air |  |
| 9 | infinity | 0.4 | 1.517 / 64.2 | cover glass |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.79138E-02 | -8.66436E-03 | 1.44295E-03 | -5.78286E-05 |
| 2 | 0 | 2.30304E-02 | -1.23879E-02 | -7.54553E-03 | 1.52176E-03 |
| 3 | -0.192438 | -4.52768E-02 | -5.9638E-02 | 4.53506E-02 | -1.37558E-01 |
| 4 | -0.63841 | 2.36462E-02 | -6.90051E-02 | -6.70726E-02 | 3.32103E-02 |
| 5 | 0 | 1.77263E-01 | -1.58128E-01 | -3.44872E-01 | 5.78867E-01 |
| 6 | 0 | 2.84342E-01 | -1.40979E-01 | 2.29327E-01 | -5.79137E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.77 | mm | 0.00708 | printed | Embodiment 4, tables 7 and 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.431097 | mm | 0.03 | printed | Embodiment 4, tables 7 and 8 in text.md |
| f_2 | focal length | position 2 | 2.47 | mm | 0.00988 | printed | Embodiment 4, tables 7 and 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.431097 | mm | 0.03 | printed | Embodiment 4, tables 7 and 8 in text.md |
| f_3 | focal length | position 3 | 4.36 | mm | 0.0174 | printed | Embodiment 4, tables 7 and 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.431097 | mm | 0.03 | printed | Embodiment 4, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on a lens face.
- The table was read by an AI from the text of the patent and traced before it was taken.
