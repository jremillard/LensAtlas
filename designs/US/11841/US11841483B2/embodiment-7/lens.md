# Wide-angle lens, 5 elements, 0.905 mm, f/2

- lens: US11841483B2/embodiment-7
- source: US11841483B2
- example: Embodiment 7 (optical lens 10g), in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.905
- f_number: 2
- half_field_deg: 109
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 5 elements and six
aspheric surfaces. The focal length is 0.905 mm at f/2, with a half field of 109 degrees.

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
- Half field: 109 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.295 | 1.086 | 1.73 / 54.1 | element 1 |
| 2 | 3.827 | 2.012 | air |  |
| 3 | 4.885 | 1.107 | 1.54 / 56 | element 2, asphere |
| 4 | 0.751 | 0.918 | air | asphere |
| 5 | 2.175 | 2.792 | 1.66 / 20.4 | element 3, asphere |
| 6 | 6.911 | 0.268 | air | asphere |
| 7 | 4.204 | 1.658 | 1.44 / 95 | element 4, stop |
| 8 | -1.596 | 0.306 | air |  |
| 9 | 7.214 | 0.822 | 1.54 / 56 | element 5, asphere |
| 10 | -3.472 | 0.1 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | infrared cut filter |
| 12 | infinity | 1.459 | air |  |
| 13 | infinity | 0.4 | 1.52 / 64.2 | cover glass |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.28 | -1.855E-02 | 1.643E-03 | -8.625E-05 | 2.524E-06 | -3.314E-08 | 1.31E-10 |
| 4 | -0.985 | -4.028E-02 | 1.046E-02 | -4.937E-03 | 7.835E-04 | -1.229E-05 | 6.213E-07 |
| 5 | -3.129 | 3.239E-02 | 6.621E-03 | -2.684E-03 | 3.108E-04 | 5.519E-06 | 6.681E-06 |
| 6 | 0 | 3.972E-02 | 1.276E-01 | -2.445E-01 | 2.392E-01 | -9.444E-26 | 0 |
| 9 | 20.1 | -7.888E-03 | -4.631E-02 | 4.617E-02 | -3.22E-02 | 1.174E-02 | -1.936E-03 |
| 10 | 2.978 | 3.743E-02 | -3.69E-02 | 2.833E-02 | -1.243E-02 | 2.746E-03 | -2.143E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.905 | mm | 0.015 | printed | table 13 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 0.837 % off the printed
  one and the image lies 28 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 1.6 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
