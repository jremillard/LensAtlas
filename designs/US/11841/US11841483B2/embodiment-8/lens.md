# Wide-angle lens, 6 elements, 1.011 mm, f/2

- lens: US11841483B2/embodiment-8
- source: US11841483B2
- example: Embodiment 8 (optical lens 10h), in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.011
- f_number: 2
- half_field_deg: 109
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 6 elements and seven
aspheric surfaces. The focal length is 1.011 mm at f/2, with a half field of 109 degrees.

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
| 1 | 10.235 | 1.067 | 1.95 / 32.3 | element 1 |
| 2 | 3.183 | 2.015 | air |  |
| 3 | 10.713 | 0.924 | 1.54 / 56 | element 2, asphere |
| 4 | 1.065 | 1.873 | air | asphere |
| 5 | 4.942 | 1.628 | 1.76 / 27.5 | element 3 |
| 6 | -4.942 | 1.124 | air |  |
| 7 | infinity | 0.072 | air | stop |
| 8 | -146.369 | 0.843 | 1.54 / 56 | element 4, asphere |
| 9 | -2.087 | 0.05 | air | asphere |
| 10 | -14.987 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.158 | 2.044 | 1.54 / 56 | element 6, asphere |
| 12 | -2.435 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | infrared cut filter |
| 14 | infinity | 1.506 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.2 | cover glass |
| 16 | infinity | 0.044 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.296E-02 | 1.441E-03 | -1.021E-04 | 3.131E-06 | -4.096E-21 | 0 |
| 4 | -0.96 | 7.637E-03 | -2.172E-03 | 2.472E-03 | -5.152E-04 | 8.981E-25 | 0 |
| 8 | 0 | -2.894E-02 | -1.85E-02 | 1.574E-02 | -1.332E-02 | -4.37E-28 | 0 |
| 9 | 0 | -2.295E-02 | 3.607E-02 | -3.704E-02 | 1.092E-02 | -4.443E-27 | 0 |
| 10 | 0 | -3.194E-02 | 2.222E-02 | -2.404E-02 | 9.259E-03 | -5.368E-26 | 0 |
| 11 | -0.656 | -1.641E-02 | -4.412E-02 | 9.714E-03 | -1.934E-03 | 3.045E-25 | 1.148E-32 |
| 12 | -0.677 | -4.009E-03 | 4.881E-05 | -2.793E-04 | 2.366E-04 | 5.544E-05 | 4.003E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.011 | mm | 0.017 | printed | table 15 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.47 % off the printed
  one and the image lies 28 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 2.5 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
