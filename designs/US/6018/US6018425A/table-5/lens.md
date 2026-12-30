# Wide-angle lens, 3 elements, 0.8518 mm, f/2.8

- lens: US6018425A/table-5
- source: US6018425A
- example: Table 5 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8518
- f_number: 2.8
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a video camera, 110 degrees wide, by Ishihara. It belongs to a set of six
lenses for 70 to 120 degrees that all use the same rear lens. The three widest lenses are the 90
degree lens with one more lens in front. It has 3 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.10151 | 0.877001 | 1.5264 | element 1 |
| 2 | 5.262 | 1.315501 | air |  |
| 3 | -13.15501 | 0.5262 | 1.5264 | element 2, asphere |
| 4 | 1.5786 | 3.529928 | air |  |
| 5 | 1.55668 | 1.512826 | 1.5264 | element 3, asphere |
| 6 | -1.74523 | 0.4385 | air | asphere |
| 7 | infinity | 0.3508 | 1.51712 | flat plate of the video camera |
| 8 | infinity | 1.323812 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.99749E-03 | -1.91211E-04 | -1.21897E-05 |
| 5 | 0 | -3.79525E-02 | -4.62606E-02 | 9.62347E-03 |
| 6 | 0 | 5.57427E-02 | 1.85043E-02 | 3.20782E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8518 | mm | 0.00341 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponents of the aspheric terms are printed without their minus sign ("0.154182E 02"); they
  are read as E-02. The rays from the axis then come together, and no other choice of signs does
  better.
- The table prints D8 = 1.266319, the same as table 3 without the front lens. The paraxial image
  lies 1.3238 mm behind the plate, and the printed ratio bf/f2 says the same (it grows from 0.6821
  in table 3). The calculated distance is used here.
- The printed viewing angle of 110 degrees is the horizontal one. The printed lengths are for a
  focal length of 1 at the 90 degree lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
