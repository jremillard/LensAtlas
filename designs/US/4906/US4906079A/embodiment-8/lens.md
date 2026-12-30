# Zoom lens, 8 elements, 9.2693 to 26.176 mm, f/2

- lens: US4906079A/embodiment-8
- source: US4906079A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2693 to 26.176
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 1
aspheric surface. The focal length is 9.2693 to 26.176 mm at f/2. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 9.2693 | 2 | 0.6 | 0.539 | 16.482 | 0.2472819 |
| 2 | 15.599 | 2 | 9.255 | 1.153 | 7.212 | 0.2477558 |
| 3 | 26.176 | 2 | 16.289 | 0.5 | 0.832 | 0.2474061 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8134 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 18.9173 | 0.57 | air |  |
| 3 | 20.3588 | 6.3 | 1.6968 / 55.52 | element 2 |
| 4 | 196.7158 | d4 | air |  |
| 5 | 37.8635 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.9014 | 3.5 | air |  |
| 7 | -18.1128 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 31.0344 | d8 | air |  |
| 9 | 22.2426 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -86.4801 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 15.9985 | 3.2821 | 1.834 / 37.16 | element 6 |
| 13 | -15.0641 | 0.31 | air |  |
| 14 | -10.8645 | 1.8819 | 1.84666 / 23.78 | element 7 |
| 15 | 16.4371 | 2.244 | air |  |
| 16 | 32.8914 | 4 | 1.7725 / 49.66 | element 8, asphere |
| 17 | -10.6783 | 1 | air |  |
| 18 | infinity | 12 | 1.51633 / 64.15 |  |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 6 | 1.54771 / 62.83 |  |
| 21 | infinity | 2.5 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.15 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.1023E-04 | -3.3203E-07 | -1.7349E-07 | 6.7607E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 26.176 | mm | 0.105 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms A6 and A10 of surface 16 are printed as "=0.33203 x 10^-6" and "= =0.67607 x
  10^-8", where the signs may be lost. With A6 = -0.33203 x 10^-6 and A10 = +0.67607 x 10^-8 the
  light meets best at all three positions (four times better than with A6 positive, forty times
  better than with A10 negative), so these are used.
- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
