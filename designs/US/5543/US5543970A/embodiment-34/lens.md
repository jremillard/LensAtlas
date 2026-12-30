# Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.79

- lens: US5543970A/embodiment-34
- source: US5543970A
- example: Embodiment 34 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 50.4
- f_number: 1.63 to 1.79
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 6.68 to 50.4 mm at f/1.63 to 1.79, with a half
field of 31.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 50.4 | 1.79 | not given | 26.543 | 1.5 | 8.4 | 6 | 5.561662 |
| 2 | 17 | 1.9 | not given | 13.773 | 14.269 | 6.057 | 8.343 | 5.561583 |
| 3 | 6.68 | 1.63 | 31.5 | 1 | 27.042 | 9.01 | 5.39 | 5.560789 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.172 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 31.153 | 5.1 | 1.691 / 54.75 | element 2 |
| 3 | 291.6 | 0.1 | air |  |
| 4 | 31.175 | 3.3 | 1.691 / 54.75 | element 3 |
| 5 | 88.623 | d5 | air |  |
| 6 | 71.429 | 1 | 1.7725 / 49.77 | element 4 |
| 7 | 10.066 | 3.6 | air |  |
| 8 | -27.794 | 1 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 13.477 | 1.4 | air |  |
| 10 | 17.486 | 2.8 | 1.7552 / 27.51 | element 6 |
| 11 | -92.197 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 12.307 | 4.3 | 1.60311 / 60.74 | element 7 |
| 14 | 111.007 | 0.1 | air |  |
| 15 | 12.109 | 3.2 | 1.67 / 57.07 | element 8 |
| 16 | 42.779 | 0.5 | air |  |
| 17 | 362.989 | 1.4 | 1.84666 / 23.82 | element 9 |
| 18 | 11.964 | 1.4 | air |  |
| 19 | 13.755 | 2.2 | 1.58913 / 61.11 | element 10 |
| 20 | 98.522 | d20 | air | asphere |
| 21 | infinity | 4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 6.4988E-05 | -1.111E-06 | 7.3647E-09 |
| 20 | 0 | 4.1342E-04 | -1.3176E-06 | 1.6445E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | Embodiment 34 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | Embodiment 34 in text.md |
| f_3 | focal length | position 3 | 6.68 | mm | 0.0267 | printed | Embodiment 34 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field of 63° is printed for the short end only.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
