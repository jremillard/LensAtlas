# Zoom lens, 8 elements, 6.7 to 37.9 mm, f/2.06 to 2.249

- lens: US5543970A/embodiment-48
- source: US5543970A
- example: Embodiment 48 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 37.9
- f_number: 2.06 to 2.249
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 6.7 to 37.9 mm at f/2.06 to 2.249. The table gives 3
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

| position | focal length | F-number | d4 | d8 | d11 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 2.249 | 18.969 | 1 | 1.8 | 0.4 | 5.5 | 0.5354212 |
| 2 | 14 | 2.222 | 10.088 | 9.881 | 1.994 | 2.239 | 3.467 | 0.5372343 |
| 3 | 6.7 | 2.06 | 1.5 | 18.469 | 3.535 | 2.664 | 1.501 | 0.5371179 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.144 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 13.184 | 0.8 | air |  |
| 3 | 13.963 | 4.5 | 1.713 / 53.93 | element 2 |
| 4 | 241.859 | d4 | air |  |
| 5 | -50.22 | 0.9 | 1.7725 / 49.77 | element 3 |
| 6 | 5.968 | 3 | air |  |
| 7 | -133.427 | 2.5 | 1.84666 / 23.82 | element 4 |
| 8 | -21.558 | d8 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 14.375 | 1.5 | 1.60311 / 60.74 | element 5 |
| 11 | -38.506 | d11 | air | asphere |
| 12 | 14.291 | 0.9 | 1.8335 / 21 | element 6 |
| 13 | 7.538 | 4 | 1.60311 / 60.74 | element 7 |
| 14 | -11.727 | d14 | air | asphere |
| 15 | 100 | 0.9 | 1.7725 / 49.77 | element 8 |
| 16 | 8.771 | d16 | air |  |
| 17 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.6057E-04 | -1.0097E-05 | 2.5546E-07 | -2.1783E-13 | -2.6835E-10 |
| 11 | 0 | 1.6513E-04 | 1.2668E-06 | -8.7748E-08 | 3.0906E-09 | 8.9845E-13 |
| 14 | 0 | 3.0882E-04 | 3.5635E-06 | -3.3888E-07 | -6.6897E-09 | -9.9916E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | Embodiment 48 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Embodiment 48 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.0268 | printed | Embodiment 48 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 14 is printed as 035635 x 10^-5, without its decimal point.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0063 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
