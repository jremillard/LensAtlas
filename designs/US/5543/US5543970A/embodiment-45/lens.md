# Zoom lens, 7 elements, 6.7 to 37.9 mm, f/2.06 to 2.423

- lens: US5543970A/embodiment-45
- source: US5543970A
- example: Embodiment 45 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 37.9
- f_number: 2.06 to 2.423
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 5 aspheric surfaces. The focal length is 6.7 to 37.9 mm at f/2.06 to 2.423. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 2.423 | 17.928 | 1 | 3.5 | 0.4 | 5.5 | 0.2004128 |
| 2 | 15 | 2.33 | 9.872 | 9.056 | 3.106 | 2.794 | 3.5 | 0.1998405 |
| 3 | 6.7 | 2.06 | 1 | 17.928 | 4.047 | 3.853 | 1.5 | 0.1988236 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.265 | 1.1 | 1.84666 / 23.82 | element 1 |
| 2 | 13.944 | 1.05 | air |  |
| 3 | 14.53 | 5 | 1.6968 / 56.47 | element 2 |
| 4 | 526.244 | d4 | air | asphere |
| 5 | -106.664 | 0.9 | 1.85 / 40.04 | element 3 |
| 6 | 6.604 | 3.1 | air |  |
| 7 | -86.979 | 2.7 | 1.84666 / 23.82 | element 4, asphere |
| 8 | -16.957 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 10.933 | 1.1 | 1.8335 / 21 | element 5, asphere |
| 11 | 7.304 | 5.5 | 1.60311 / 60.74 | element 6 |
| 12 | -6.733 | d12 | air | asphere |
| 13 | 100 | 0.9 | 1.7725 / 49.77 | element 7 |
| 14 | 8.771 | d14 | air |  |
| 15 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.1295E-06 | 1.2707E-07 | -4.6281E-09 | 6.3589E-11 | -3.1068E-13 |
| 7 | 0 | -1.9167E-04 | -1.1732E-05 | 1.081E-07 | 5.8508E-09 | -5.7012E-10 |
| 8 | 0 | -3.5635E-04 | 1.1166E-06 | -4.8848E-07 | -1.7449E-08 | 5.5823E-11 |
| 10 | 0 | -4.0851E-04 | -1.5122E-05 | 7.1923E-08 | -1.3398E-08 | -3.7093E-10 |
| 12 | 0 | 5.219E-04 | -1.2879E-05 | -1.2505E-07 | -5.6795E-10 | 9.1969E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | Embodiment 45 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | Embodiment 45 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.0268 | printed | Embodiment 45 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 10 is printed as +0.40851 x 10^-3; the lens is only sharp with the minus sign.
- A6 of surface 8 is printed as 0.11166 x 10^-4; with 10^-5 the light meets four times better at all
  three positions, so that is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.016 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
