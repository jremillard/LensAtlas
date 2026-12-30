# Eyepiece of a single-lens reflex finder, behind a pentaprism, 3 elements, 56.58 to 52.39 mm

- lens: US9372335B2/embodiment-3
- source: US9372335B2
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 56.58 to 52.39
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece of a single-lens reflex finder, behind a pentaprism by Ricoh Imaging from the patent
"Finder optical system". It has 3 elements with 4 aspheric surfaces. The focal length is 56.58 to
52.39 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Field: not given in the text.
- Image plane: the focusing screen, at the printed distance (the last thickness).

| position | focal length | object distance | d3 | d5 |
|---|---|---|---|---|
| 1 | 56.58 | -1000 | 2.297 | 2.935 |
| 2 | 60.6 | -322.581 | 3.637 | 1.595 |
| 3 | 52.39 | 666.667 | 0.677 | 4.555 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18.7 | air | stop |
| 2 | -11.571 | 6 | 1.52538 / 56.3 |  |
| 3 | -14.157 | d3 | air | asphere |
| 4 | 23.686 | 5.6 | 1.52538 / 56.3 |  |
| 5 | -38.154 | d5 | air | asphere |
| 6 | -34.892 | 2.55 | 1.62133 / 25.0 | asphere |
| 7 | 128.603 | 1.922 | air | asphere |
| 8 | infinity | 69.248 | 1.51633 / 64.1 | plane plate |
| 9 | infinity | 2.55 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.516E-05 | 1.036E-07 | 0 |
| 5 | 0 | 9.168E-05 | -5.229E-07 | 1.298E-09 |
| 6 | 0 | 0 | 1.461E-07 | 0 |
| 7 | 0 | -3.144E-05 | 3.534E-07 | -3.7E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.58 | mm | 0.226 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 52.39 | mm | 0.21 | printed | lens table in text.md |
| image_1 | distance of the focusing screen from the last surface | position 1, light from the object distance given above | 2.55 | mm | 0.48 | printed | lens table in text.md |
| image_2 | distance of the focusing screen from the last surface | position 2, light from the object distance given above | 2.55 | mm | 0.551 | printed | lens table in text.md |
| image_3 | distance of the focusing screen from the last surface | position 3, light from the object distance given above | 2.55 | mm | 0.412 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the focusing screen to the eye. Here the lens is turned round
  and the light goes from the eye to the focusing screen, as is usual for calculating eyepieces, so
  the focusing screen is the picture. Radii and aspheric terms have the other sign. Surface n here
  is surface 10 - n of the patent counted from the focusing screen.
- Set for an eye that looks at a picture at -1, -3.1, +1.5 dioptres, so the light from the eye runs
  together (negative numbers) or apart (positive ones) at that distance: a negative object distance
  is a point on the side of the lens.
- The stop is the pupil of the eye.
- The long glass block is the pentaprism, drawn straight.
- The middle lens moves for the sight of the user.
- The table was read by an AI from the text of the patent and traced before it was taken.
