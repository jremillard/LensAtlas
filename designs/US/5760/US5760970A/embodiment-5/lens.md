# Zoom lens, 9 elements, 39.14 to 126.2 mm, f/4.8 to 10.5

- lens: US5760970A/embodiment-5
- source: US5760970A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 126.2
- f_number: 4.8 to 10.5
- half_field_deg: 28.4 to 9.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens of high magnification". It has 9
elements and 3 aspheric surfaces. The focal length is 39.14 to 126.2 mm at f/4.8 to 10.5, with a
half field of 28.4 to 9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.8 | 28.4 | 2.142 | 13.998 | 8.813 |
| 2 | 70.262 | 7.1 | 17.3 | 13.401 | 6.21 | 32.076 |
| 3 | 126.2 | 10.5 | 9.8 | 22.85 | 1.322 | 71.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.891 | 3.7 | 1.84666 / 23.78 | element 1 |
| 2 | 15.853 | 0.23 | air |  |
| 3 | 12.934 | 0.43 | 1.52725 / 42.3 | element 2, asphere |
| 4 | 14.298 | 2.76 | 1.54814 / 45.82 | element 3 |
| 5 | 23.455 | d5 | air |  |
| 6 | infinity | 3.124 | air | stop |
| 7 | -9.23 | 1.4 | 1.7995 / 42.34 | element 4 |
| 8 | -13.409 | 0.1 | air |  |
| 9 | 45.46 | 4.63 | 1.48749 / 70.44 | element 5 |
| 10 | -9.7289 | 0.2 | 1.52725 / 42.3 | element 6 |
| 11 | -11.224 | d11 | air | asphere |
| 12 | -59.749 | 3.71 | 1.68893 / 31.16 | element 7 |
| 13 | -21.199 | 0.2 | 1.52725 / 42.3 | element 8 |
| 14 | -33.677 | 2.43 | air | asphere |
| 15 | -13.8729 | 1.6 | 1.6968 / 55.46 | element 9 |
| 16 | 480.505 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.2259 | 2.969E-06 | -1.1515E-07 | 2.2574E-09 | -1.5781E-11 |
| 11 | -0.44556 | 4.7693E-05 | 3.4569E-07 | -1.5102E-08 | 2.3029E-10 |
| 14 | 6.1858 | -5.4976E-05 | 2.3559E-07 | -2.2466E-09 | 8.1111E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.813 | mm | 0.23484 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 70.262 | mm | 0.281 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.076 | mm | 0.421572 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 126.2 | mm | 0.505 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.37 | mm | 0.7572 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The elements numbered 2', 4' and 5' in the patent are thin resin layers on the glass lenses. They
  count as elements here.
- The printed focal lengths of the first two groups also follow: f_1 / f_T = 1.253 and f_2 / f_W =
  0.710.
- The patent prints C = 2.24660E-9 for surface 14. The minus sign is lost: US5745299A, embodiment 2,
  prints the same lens with -2.2466E-9, and only so are the rays sharp at full aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
