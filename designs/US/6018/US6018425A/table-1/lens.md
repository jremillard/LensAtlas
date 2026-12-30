# Wide-angle lens, 2 elements, 1.3082 mm, f/2.8

- lens: US6018425A/table-1
- source: US6018425A
- example: Table 1 in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3082
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a video camera, 70 degrees wide, by Ishihara. It belongs to a set of six
lenses for 70 to 120 degrees that all use the same rear lens. It has 2 elements.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.10151 | 0.5262 | 1.5264 | element 1, asphere |
| 2 | 1.5786 | 2.411752 | air |  |
| 3 | 1.55668 | 1.512826 | 1.5264 | element 2, asphere |
| 4 | -1.74523 | 0.4385 | air | asphere |
| 5 | infinity | 0.3508 | 1.51712 | flat plate of the video camera |
| 6 | infinity | 1.457646 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.54182E-03 | 1.66538E-04 | -2.56626E-05 |
| 3 | 0 | -3.79525E-02 | -4.62606E-02 | 9.62347E-03 |
| 4 | 0 | 5.57427E-02 | 1.85043E-02 | 3.20782E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3082 | mm | 0.00523 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.457646 | mm | 0.0078492 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponents of the aspheric terms are printed without their minus sign ("0.154182E 02"); they
  are read as E-02. The rays from the axis then come together, and no other choice of signs does
  better.
- The printed viewing angle of 70 degrees is the horizontal one. The printed lengths are for a focal
  length of 1 at the 90 degree lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
