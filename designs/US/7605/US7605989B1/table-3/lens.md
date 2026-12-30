# Folded phone camera lens with a prism and a micromirror focus, f/2.8, embodiment 3

- lens: US7605989B1/table-3
- source: US7605989B1
- example: Embodiment 3, Table 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 2.8187
- half_field_deg: 23.54
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat camera lens by Angstrom and Stereo Display for phones, from the patent "Compact
auto-focus image taking lens system with a micromirror array lens and a lens-surfaced prism". A
prism with curved faces turns the light by 90 degrees; behind two small lenses an array of tiny
mirrors turns it again and sets the focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.93102 | 0.3902 | 1.53199 / 66.09 | asphere |
| 2 | infinity | 0.48775 | 1.53199 / 66.09 | lies unfolded: the prism face that reflects |
| 3 | -0.42744 | 0.04762 | air | the stop is behind this surface, asphere |
| 4 | 0.49031 | 0.18171 | 1.73534 / 28.43 | asphere |
| 5 | 0.21264 | 0.08061 | air | asphere |
| 6 | 1.14783 | 0.29265 | 1.5258 / 66.62 | asphere |
| 7 | -0.63617 | 0.35118 | air | asphere |
| 8 | infinity | 0.3902 | air | micromirror array, unfolded |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 2.31123 |
| 3 | -4.53878 |
| 4 | -4.21298 |
| 5 | -2.48441 |
| 6 | -1.19719 |
| 7 | -2.10327 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.002 | printed | text: "normalized by the effective focal length" |
| bf | paraxial image distance from the last surface |  | 0.3902 | mm | 0.012 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is unfolded here: the light goes straight on where the patent has the prism face R2 and
  the micromirror array R8, both flat.
- The printed radii R3 to R7 have the sign that belongs to light turned round by the reflection at
  R2, although the distances are printed positive. So their signs are reversed here. This is the
  only choice of signs of the 64 that gives the focal length 1; it also gives a sharp picture.
- Traced in space, points at 0, 10 and 20 degrees are blurred over 0.78, 0.89, 1.04 thousandths of
  the focal length rms with two thirds of the full aperture, so the conic constants are right.
- All lengths are in units of the focal length.
- Embodiments 1 and 4 are left out: Table 2 repeats the line of surface R5 for R6, and Table 4
  repeats line R2 of Table 3, so the numbers of these surfaces are lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
