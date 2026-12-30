# Zoom lens, 13 elements, 1 to 9.52 mm, f/1.66 to 2.74

- lens: US6674580B2/example-2
- source: US6674580B2
- example: Second Numerical Example in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.52
- f_number: 1.66 to 2.74
- half_field_deg: 28.25 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera using the same". It has
13 elements and 4 aspheric surfaces. The focal length is 1 to 9.52 mm at f/1.66 to 2.74, with a half
field of 28.25 to 3.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 28.25 | 0.14 | 1.42 | 1.72 | 0.53 | 0.3930114 |
| 2 | 4.92 | not given | not given | 2.28 | 0.34 | 1.08 | 1.17 | 0.3886573 |
| 3 | 9.52 | 2.74 | 3.25 | 2.69 | 0.14 | 1.86 | 0.39 | 0.3630928 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.938 | 0.23 | 1.84666 / 23.9 | element 1 |
| 2 | 3.633 | 1.26 | 1.51633 / 64.1 | element 2 |
| 3 | -16.603 | 0.03 | air |  |
| 4 | 2.893 | 0.78 | 1.696797 / 55.5 | element 3 |
| 5 | 7.514 | d5 | air |  |
| 6 | 5.442 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.753 | 0.41 | air |  |
| 8 | -1 | 0.14 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.125 | 0.42 | 1.84666 / 23.9 | element 6 |
| 10 | -8.116 | d10 | air |  |
| 11 | infinity | 0.17 | air | stop |
| 12 | 1.88 | 0.75 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -2.087 | 0.03 | air | asphere |
| 14 | 5.484 | 0.43 | 1.712995 / 53.9 | element 8 |
| 15 | -3.443 | 0.12 | 1.84666 / 23.9 | element 9 |
| 16 | 3.676 | d16 | air |  |
| 17 | 1.912 | 0.49 | 1.51633 / 95.1 | element 10, asphere |
| 18 | -6.717 | d18 | air |  |
| 19 | infinity | 0.38 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.15 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.18 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -5.94087 | -7.64728E-01 | 1.15668E+00 | 9.87489E-01 | -1.15001E+01 | -3.37181E+01 |
| 12 | -5.97879 | 4.66179E-02 | -4.48768E-03 | -1.24657E-03 | -2.75809E-03 | 0 |
| 13 | -2.19001 | -1.01764E-02 | 1.89549E-02 | 5.68239E-03 | -1.01019E-02 | 0 |
| 17 | -3.43739 | 4.07514E-02 | -2.22021E-02 | 6.82069E-02 | 1.48043E-01 | -9.22867E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Second Numerical Example in text.md |
| f_2 | focal length | position 2 | 4.92 | mm | 0.0197 | printed | Second Numerical Example in text.md |
| f_3 | focal length | position 3 | 9.52 | mm | 0.0381 | printed | Second Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.5984). The
  spaces are printed with two digits only.
- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The last space of the table is called D15; it is D16, because D15 is a glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
