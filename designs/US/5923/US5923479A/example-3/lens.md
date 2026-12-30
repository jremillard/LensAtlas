# Wide-angle lens, 10 elements, 19.9927 mm, f/4.29

- lens: US5923479A/example-3
- source: US5923479A
- example: Example 3 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.9927
- f_number: 4.29
- half_field_deg: 29.039
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 10
elements and 1 aspheric surface. The focal length is 19.9927 mm at f/4.29, with a half field of
29.039 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.039 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.6111 | 3.4547 | 1.6935 / 53.21 | element 1 |
| 2 | 1282.1286 | 2.9558 | air |  |
| 3 | 52.048 | 1.0022 | 1.744 / 44.78 | element 2 |
| 4 | 20.4865 | 4.9718 | air |  |
| 5 | 60.7226 | 1.8473 | 1.7 / 48.08 | element 3 |
| 6 | 20.1417 | 20.8297 | air |  |
| 7 | 118.2838 | 2.2004 | 1.74 / 28.28 | element 4 |
| 8 | -63.1628 | 13.3483 | air |  |
| 9 | infinity | 2.2723 | air | stop |
| 10 | 180.4982 | 0.8 | 1.744 / 44.78 | element 5 |
| 11 | 19.9711 | 1.5059 | air |  |
| 12 | 22.1647 | 2 | 1.74 / 28.28 | element 6 |
| 13 | 32.5331 | 2.6506 | air |  |
| 14 | -128.7956 | 4.0067 | 1.51633 / 64.14 | element 7 |
| 15 | -21.6087 | 26.3204 | air |  |
| 16 | -82.9637 | 3.7 | 1.69895 / 30.13 | element 8 |
| 17 | 49.7512 | 0.3108 | air |  |
| 18 | 50.1755 | 10.5843 | 1.48749 / 70.23 | element 9 |
| 19 | -27.387 | 2.1478 | air |  |
| 20 | 52.3231 | 4.7606 | 1.51742 / 52.43 | element 10 |
| 21 | -198.4388 | 2.6832 | air |  |
| 22 | 1506000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 23 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 24 | infinity | 1.6247 | air |  |
| 25 | infinity | 18.5 | 1.51633 / 64.14 | filter or prism block |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 50.5 | 1.6968 / 55.53 | filter or prism block |
| 28 | infinity | 1.5001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -1 | -3.1088E-10 | -3.8518E-13 | 3.1844E-15 | -6.5823E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.9927 | mm | 0.08 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.5001 | mm | 0.1199562 | printed | Example 3 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 28, with the diffractive surface |  | 39.581 | mm | 0.317 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** A8 of surface 22 is printed as -3.1844 x 10^-15. Used here: +3.1844 x
  10^-15. With the printed sign the light of the edge of the picture spreads over 0.7 mm; with the
  plus sign the lens is as sharp as the other examples over the whole picture. No other single
  change does that.
- The focal length of the front group is printed as -181.600. The table gives -187.602, with the
  printed focal length and back focal length of the whole lens, so the printed number is probably a
  misprint for -187.600.
- The index of surface 12 is printed as 1.74400 with the Abbe number 28.28. Used here: 1.74000, the
  index of the catalog glass with this Abbe number. The printed focal length and back focal length
  then follow to four digits.
- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
