# Camera lens, 3 elements, 100 mm, f/2.81

- lens: US7072123B2/embodiment-2
- source: US7072123B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.81
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of three single elements by Fujinon for a small electronic camera, in numbers for f = 100 mm.
The stop is in front of the lens. The first two lenses are plastic with aspheric faces, the third is
glass with a flat rear face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.04 | air | stop |
| 2 | 102.557 | 25.34 | 1.53039 / 55.2 | element 1, asphere |
| 3 | -54.191 | 16.05 | air | asphere |
| 4 | -19.06 | 25.62 | 1.58364 / 30.3 | element 2, asphere |
| 5 | -37.325 | 2.82 | air | asphere |
| 6 | 126.252 | 44.77 | 1.713 / 53.8 | element 3 |
| 7 | infinity | 18 | air |  |
| 8 | infinity | 14.13 | 1.54212 / 59.4 | cover glass |
| 9 | infinity | 26.00159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.1934E-05 | -1.2208E-06 | -1.4862E-08 | 2.6308E-11 | -3.7054E-14 |
| 3 | 0 | 0 | -6.4467E-06 | -2.9551E-09 | 6.9281E-12 | -7.1618E-15 |
| 4 | -0.939 | 0 | -5.2026E-06 | 2.8839E-08 | -2.023E-11 | 5.9253E-15 |
| 5 | -6.627 | 0 | -9.9438E-06 | 1.3874E-08 | -5.5565E-12 | 8.2118E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.5 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 2 has a term A2, which changes the power a little: with it the focal length is 100.44 mm,
  without it 100.00 mm. The patent leaves it out in its focal length.
- The patent prints K in its own formula as 1 + K.
- The printed last space, 10.16 mm, does not fit. The calculated paraxial image is 26.00 mm behind
  the cover glass, and the printed back focal length of 52.52 mm without the cover glass gives 25.4
  mm. The paraxial image is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
