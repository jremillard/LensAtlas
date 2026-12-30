# Zoom lens, 11 elements, 1 to 7.88 mm, f/1.85 to 2.9

- lens: US5299064A/example-6
- source: US5299064A
- example: Example 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.88
- f_number: 1.85 to 2.9
- half_field_deg: 28.45 to 3.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 7.88 mm at f/1.85 to 2.9, with a half
field of 28.45 to 3.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 28.45 | 0.14 | 2.29 | 0.77 | 0.44 | 0.2049227 |
| 2 | 3.01 | not given | not given | 1.43 | 1 | 0.34 | 0.88 | 0.1929472 |
| 3 | 7.88 | 2.9 | 3.95 | 2.19 | 0.24 | 0.77 | 0.44 | 0.2095394 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.4359 | 0.1525 | 1.84666 / 23.8 | element 1 |
| 2 | 2.5787 | 0.6998 | 1.51742 / 52.4 | element 2 |
| 3 | -16.3638 | 0.0254 | air |  |
| 4 | 2.6694 | 0.5305 | 1.744 / 44.8 | element 3 |
| 5 | 22.3433 | d5 | air |  |
| 6 | 22.3901 | 0.0847 | 1.883 / 40.8 | element 4 |
| 7 | 0.8133 | 0.3644 | air |  |
| 8 | -1.3274 | 0.0847 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1738 | 0.2966 | 1.84666 / 23.8 | element 6 |
| 10 | 64.5759 | d10 | air |  |
| 11 | infinity | 0.19 | air | stop |
| 12 | 1.47091 | 0.6017 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -21.2964 | d13 | air |  |
| 14 | 1.7851 | 0.0847 | 1.84666 / 23.8 | element 8 |
| 15 | 0.8965 | 0.6872 | 1.58313 / 59.4 | element 9 |
| 16 | -3.68405 | d16 | air | asphere |
| 17 | -4.0195 | 0.1017 | 1.81474 / 37 | element 10 |
| 18 | 14.3067 | 0.5085 | air | asphere |
| 19 | infinity | 0.8983 | 1.51633 / 64.2 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.61479E-02 | -6.13609E-03 | -5.1144E-03 |
| 16 | 0 | 5.95094E-02 | -3.14558E-02 | -1.60938E-02 |
| 18 | 0 | -1.0003E-02 | 3.2828E-01 | -5.5815E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 3.01 | mm | 0.02 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 7.88 | mm | 0.02 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
