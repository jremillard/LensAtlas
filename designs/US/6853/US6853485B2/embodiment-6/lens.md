# Whole endoscope with one relay, 4 pieces of glass or plastic, 60 degrees

- lens: US6853485B2/embodiment-6
- source: US6853485B2
- example: Embodiment 6, table 6 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -7.817
- half_field_deg: 30.0
- wavelength_um: 0.5461
- reading: AI

## Description

A whole rigid endoscope: objective, field lens and relays, drawn up as one system instead of
separate parts that are each corrected. That needs far fewer and weaker curves. The entrance pupil
lies in front of the first lens, which leaves room for a prism that turns the view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 0.312 mm diameter at the stop.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | air |  |
| 2 | 4.9 | 2.5 | 1.4938 / 57.0 | acrylic, asphere |
| 3 | -2.9 | 18.6 | air | asphere |
| 4 | infinity | 2 | 1.4938 / 57.0 | acrylic |
| 5 | -8.8 | 24 | air | asphere |
| 6 | -7 | 1.2 | 1.5901 / 29.6 | polycarbonate, asphere |
| 7 | infinity | 2 | 1.6543 / 58.3 | LAKN7 |
| 8 | -6.55 | 40.51 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1.5 |
| 3 | -2.5 |
| 5 | -0.7 |
| 6 | 1.4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -7.817 | mm | 0.054719 | printed | EFL |
| bf | image distance |  | 40.51 | mm | 0.20255 | printed | TH of the last surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The indexes are those of the same tables in US5633754A, an earlier patent of the family, which
  prints them with four decimals. The table of indexes here has three.
- The aperture is the diameter of the entrance pupil in the table.
- Numerical aperture 0.025 at the image (Table 20).
- The table was read by an AI from the text of the patent and traced before it was taken.
