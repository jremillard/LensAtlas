# Wide-angle lens, 6 elements, 0.811 mm, f/2

- lens: US11841483B2/embodiment-2
- source: US11841483B2
- example: Embodiment 2 (optical lens 10b), in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.811
- f_number: 2
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 6 elements and eight
aspheric surfaces. The focal length is 0.811 mm at f/2, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.126 | 0.568 | 1.87 / 40.7 | element 1 |
| 2 | 3.694 | 2.001 | air |  |
| 3 | -5.636 | 0.949 | 1.54 / 56 | element 2, asphere |
| 4 | 1.802 | 1.392 | air | asphere |
| 5 | 53.543 | 3.495 | 1.95 / 18 | element 3 |
| 6 | -5.738 | 0.103 | air |  |
| 7 | infinity | 0.315 | air | stop |
| 8 | 4.651 | 1.331 | 1.54 / 56 | element 4, asphere |
| 9 | -1.491 | 0.03 | air | asphere |
| 10 | -3.246 | 0.5 | 1.66 / 20.4 | element 5, asphere |
| 11 | 1.85 | 0.105 | air | asphere |
| 12 | 2.156 | 1.559 | 1.54 / 56 | element 6, asphere |
| 13 | -1.898 | 0.292 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.1 | infrared cut filter |
| 15 | infinity | 1.205 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.1 | cover glass |
| 17 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.584E-02 | -2.261E-02 | 3.231E-03 | -2.663E-04 | 1.183E-05 | -2.174E-07 |
| 4 | 0 | 5.212E-02 | 1.781E-01 | -2.209E-01 | 1.069E-01 | -2.466E-02 | 2.177E-03 |
| 8 | 0 | -2.352E-02 | -2.671E-02 | 1.62E-02 | -1.254E-02 | 0 | 0 |
| 9 | 0 | 5.114E-02 | -4.579E-02 | 3.668E-02 | -7.438E-03 | 0 | 0 |
| 10 | 0 | -3.813E-02 | -7.042E-03 | 1.614E-02 | -3.05E-03 | 0 | 0 |
| 11 | 0 | -1.155E-01 | 4.785E-02 | -1.552E-02 | 1.322E-03 | 0 | 0 |
| 12 | 0 | -7.486E-02 | 8.536E-03 | 7.646E-03 | -3.287E-03 | 4.431E-04 | 0 |
| 13 | 0 | 2.818E-02 | 1.053E-02 | -1.848E-02 | 1.35E-02 | -4.489E-03 | 7.129E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.811 | mm | 0.014 | printed | table 3 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.66 % off the printed
  one and the image lies 33 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 1.9 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
