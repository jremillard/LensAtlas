# Eyepiece for a head-mounted display, 29 mm, FIG. 6

- lens: US6903875B2/example-5
- source: US6903875B2
- example: Tables 14 and 15, in text.md
- type: headset eyepiece
- elements: 7
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 29.0
- wavelength_um: 0.54607
- reading: AI

## Description

A plastic eyepiece by Carl Zeiss for a small display in front of the eye. A negative lens stands at
the display, then a positive lens, a prism that turns the light, and a positive lens at the eye. It
has no grooves. A pair of cemented lenses next to the eye corrects the colors instead.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.07 nm, calculated from the printed index and Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 15.506 in front of surface 1.
- Entrance pupil diameter 8.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness. It is the display.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.77272 | 5.819 | 1.4938 | F10, asphere |
| 2 | -54.24851 | 1.5 | 1.5971 | F9 |
| 3 | 19.91802 | 0.3 | air | F8 |
| 4 | 14.46313 | 4.5 | 1.4938 | F7, asphere |
| 5 | infinity | 10.5 | 1.4938 | F6 |
| 6 | infinity | 10.5 | 1.4938 | F5 |
| 7 | infinity | 4.5 | 1.4938 | F4 |
| 8 | -14.46313 | 6.3 | air | F3, asphere |
| 9 | -11.62924 | 1.2 | 1.5971 | F2 |
| 10 | -47.42856 | 2.1 | air | F1, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.17928E-05 | -1.95818E-07 | 4.35578E-10 |
| 4 | 0 | -1.00975E-04 | 1.50265E-07 | -1.17337E-10 |
| 8 | 0 | 1.00975E-04 | -1.50265E-07 | 1.17337E-10 |
| 10 | 0 | 5.87358E-04 | -9.56533E-06 | 3.0055E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the display |  | 2.1 | mm | 0.05 | printed | Tables 14 and 15, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts from the display to the eye (F1, F2 …). Here the table goes from the eye to the
  display, so the order and all signs are turned around. The remarks give the number of the patent.
- The two prism halves turn the light by 90 degrees; here the path is straight.
- Ray trace: the focal length is 28.997 mm in all five examples of the patent, and parallel light
  from the eye comes together 0.006 mm from the display.
- The last term of F7 is printed 0.117337 × 10^-8 and that of F3 -0.117337 × 10^-9. All other
  numbers of the two surfaces are mirror images. Here both have the power -9.
- The pupil of 8 mm and the field of 25 degrees are told for the invention as a whole.
- The table was read by an AI from the text of the patent and traced before it was taken.
