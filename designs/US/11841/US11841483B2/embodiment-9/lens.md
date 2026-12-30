# Wide-angle lens, 5 elements, 1.105 mm, f/2

- lens: US11841483B2/embodiment-9
- source: US11841483B2
- example: Embodiment 9 (optical lens 10i), in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.105
- f_number: 2
- half_field_deg: 103.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 5 elements and six
aspheric surfaces. The focal length is 1.105 mm at f/2, with a half field of 103.5 degrees.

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
- Half field: 103.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.155 | 0.65 | 1.95 / 32.3 | element 1 |
| 2 | 3.119 | 2.483 | air |  |
| 3 | -4.59 | 0.802 | 1.53 / 55.4 | element 2, asphere |
| 4 | 2.093 | 2.04 | air | asphere |
| 5 | 4.61 | 2.13 | 1.9 / 31.3 | element 3 |
| 6 | -5.331 | 0.064 | air |  |
| 7 | infinity | 1.084 | air | stop |
| 8 | 4.448 | 0.525 | 1.64 / 23.2 | element 4, asphere |
| 9 | 0.711 | 0.008 | 1.5 / 65 | adhesive layer, plate, asphere |
| 10 | 0.711 | 2.3 | 1.53 / 56 | element 5, asphere |
| 11 | -2.134 | 0.372 | air | asphere |
| 12 | infinity | 0.3 | 1.52 / 64.2 | infrared cut filter |
| 13 | infinity | 1.302 | air |  |
| 14 | infinity | 0.4 | 1.52 / 64.2 | cover glass |
| 15 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -18.532 | 4.99E-03 | -5.33E-04 | 2.986E-05 | -1.84E-06 | -5.997E-09 | 1.158E-08 |
| 4 | -3.833 | 8.744E-02 | -1.432E-02 | 8.402E-03 | -8.942E-04 | -3.432E-04 | 8.628E-05 |
| 8 | -17.822 | -2.517E-02 | -6.305E-03 | 1.034E-03 | 0 | 0 | 0 |
| 9 | -0.965 | -9.415E-02 | 5.561E-03 | 0 | 0 | 0 | 0 |
| 10 | -0.965 | -9.415E-02 | 5.561E-03 | 0 | 0 | 0 | 0 |
| 11 | -1.735 | -1.283E-02 | -9.163E-03 | 5.607E-03 | -2.305E-03 | 5.51E-04 | -7.434E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.105 | mm | 0.019 | printed | table 17 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.23 % off the printed
  one and the image lies 49 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 10 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
