# Folded flat camera lens, 4 mm, 63 degrees

- lens: US6850279B1/table-1
- source: US6850279B1
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 3.98
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for very flat devices. A mirror behind the first lens turns the light by 90
degrees, so the lens lies flat in the case. A group of four parts behind the mirror makes the
picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1031 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.82798 | 0.62491 | 1.57250 | BAK50 |
| 2 | 3.08561 | 5.58338 | air | a mirror stands behind this lens and turns the light by 90 degrees; drawn straight |
| 3 | 14.03706 | 2.20607 | 1.58900 | BAFN6 |
| 4 | -5.85567 | 0.27864 | air |  |
| 5 | 2.89064 | 0.67185 | 1.54739 |  |
| 6 | 20.0553 | 0.05665 | air |  |
| 7 | infinity | 0.17353 | air | stop |
| 8 | -16.94942 | 0.62243 | 1.63636 |  |
| 9 | 2.89336 | 0.19691 | air |  |
| 10 | 9.22677 | 1.10781 | 1.75520 |  |
| 11 | 2.9943 | 0.7747 | 1.65160 |  |
| 12 | -7.23099 | 5.60296 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | Table 1, in text.md |
| image | paraxial image behind the last surface |  | 5.60296 | mm | 0.08 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the surfaces behind the mirror with turned signs. Here the light path is drawn
  straight and the signs are those of a straight lens. The space behind surface 2 is the sum of
  2.79169 on both sides of the mirror.
- A second mirror stands 3.65 mm behind the last lens, 1.95 mm in front of the picture. It is left
  out too.
- Two numbers for the field are printed: a half field of 33 degrees for the preferred lens and 63
  degrees in full for the plots. The second is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
