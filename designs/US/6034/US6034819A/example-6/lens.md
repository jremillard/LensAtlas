# Diffractive lens for a light-emitting diode, 1 lens and dome, 5.69 mm, f/0.6

- lens: US6034819A/example-6
- source: US6034819A
- example: Example 6 in text.md
- type: collimator lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.7603
- half_field_deg: 5.1
- wavelength_um: 0.9
- reading: AI

## Description

A collimator lens by Olympus Optical Co., Ltd. from the patent "Diffractive optical element both
surfaces of which comprise diffractive surfaces". It has 1 elements and 2 aspheric surfaces. The
focal length is 8.7603 mm, with a half field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 900 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 9.48.
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.91509 | 0 | 1533 | diffractive layer, asphere |
| 2 | 5.9162 | 7 | 1.48536 | element 1 |
| 3 | 32.94377 | 0 | 1533 | diffractive layer |
| 4 | 32.86706 | 0.5 | air | asphere |
| 5 | 2 | 3 | 1.54 | dome of the light-emitting diode, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.5948E-10 | -2.211E-09 | 8.6312E-11 | -1.2705E-12 |
| 4 | 0 | 2.0995E-06 | 1.2904E-08 | 4.1043E-09 | 8.0099E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 3 | mm | 0.02 | printed | Example 6 in text.md |
| efl_air | focal length in the resin divided by its index 1.54 |  | 5.69 | mm | 0.0228 | printed | Example 6 in text.md |
| f_lens | focal length of the diffractive lens alone, surfaces 1 to 4 |  | 12.01 | mm | 0.05 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive lens on both faces of one plastic lens. The patent describes each diffractive face as
  a layer without thickness and with the very high index 1001 (d line) or 1533 (900 nm): the small
  difference between the two radii gives the bending by the rings. The dispersion of the layer is
  that of diffraction (Abbe number -3.45).
- The lens makes a parallel beam from a light-emitting diode in a dome of resin with the index 1.54.
  The table runs against the light: the beam side comes first, the diode last. The printed focal
  length 5.69 mm is the calculated one (8.760 mm in the resin) divided by 1.54.
- All indices are for 900 nm. The beam diameter is the printed focal length divided by the printed
  F-number 0.6.
- Two misprints are corrected. Radius 4 is printed as 32.8706, one digit short of the others; it is
  taken as 32.86706. The space 4 is printed as 3.000; it is taken as 0.500. Then the focal length of
  the diffractive lens (12.01), the focal length of the whole (5.69) and the place of the diode all
  follow within 0.1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
