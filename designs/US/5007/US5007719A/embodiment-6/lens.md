# Zoom lens, 15 elements, 18.424 to 28.256 mm, f/3.45 to 5.13

- lens: US5007719A/embodiment-6
- source: US5007719A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 18.424 to 28.256
- f_number: 3.45 to 5.13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal imaging optical system having
moire eliminating function". It has 15 elements with spherical surfaces only. The focal length is
18.424 to 28.256 mm at f/3.45 to 5.13. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the paraxial image of the object, which agrees with the printed distance fB (7.749)
  to 0.01.

| position | focal length | object distance | F-number | d5 | d7 | d11 | d18 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.484 | -500 | 3.45 | 0.897 | 0.75 | 2.509 | 5.263 | 7.748762 |
| 2 | 18.424 | -500 | 3.45 | 2.157 | 1.5 | 0.5 | 5.263 | 7.748583 |
| 3 | 28.256 | -500 | 5.13 | 0.655 | 0.75 | 7.414 | 0.6 | 7.748908 |
| 4 | 28.161 | -500 | 5.13 | 1.915 | 1.5 | 5.405 | 0.6 | 7.748512 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 | element 1 |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 | element 2 |
| 5 | infinity | d5 | air |  |
| 6 | 23.9554 | 1.9496 | 1.51633 / 64.15 | element 3 |
| 7 | -17.648 | d7 | air |  |
| 8 | -9.8618 | 1.5 | 1.57845 / 41.52 | element 4 |
| 9 | 14.7709 | 3.224 | air |  |
| 10 | 53.2658 | 3 | 1.58913 / 60.97 | element 5 |
| 11 | -11.0619 | d11 | air |  |
| 12 | infinity | 5.3631 | 1.54869 / 45.55 | element 6 |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 1.1 | 1.84666 / 23.78 | element 7 |
| 15 | -18 | 0.5 | 1.816 / 46.62 | element 8 |
| 16 | 20.4345 | 1.5 | air |  |
| 17 | -20.6834 | 1 | 1.816 / 46.62 | element 9 |
| 18 | 262.0301 | d18 | air |  |
| 19 | infinity | 2 | 1.72916 / 54.68 | element 10 |
| 20 | -22.4171 | 0.24 | air |  |
| 21 | 25.2778 | 4 | 1.6968 / 55.52 | element 11 |
| 22 | -12.2403 | 1 | 1.69895 / 30.12 | element 12 |
| 23 | -130.2862 | 0.24 | air |  |
| 24 | 16.2935 | 3.5404 | 1.72916 / 54.68 | element 13 |
| 25 | infinity | 1.164 | 1.863 / 41.53 | element 14 |
| 26 | 24.3054 | 2.244 | air |  |
| 27 | infinity | 8.9583 | 1.54869 / 45.55 | element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.484 | mm | 0.0739 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 28.256 | mm | 0.113 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the patent prints no distance. With an object 500 behind surface 1 (light which comes in
  slightly convergent, as from the eyepiece of an endoscope) the image falls on the printed distance
  fB, so this was taken, as for the other embodiments.
- The largest image height is 2.2 at the wide end and 3.18 at the long end.
- Positions 1 and 3 are the settings with much spherical aberration (against moire), positions 2 and
  4 those with little. The patent prints one focal length for each pair; in positions 2 and 4 it is
  0.3 % shorter.
- The text prints the thickness of surface 4 as d_5.
- The table was read by an AI from the text of the patent and traced before it was taken.
