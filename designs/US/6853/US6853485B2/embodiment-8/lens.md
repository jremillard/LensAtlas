# Whole endoscope with one relay, 5 pieces of glass or plastic, 60 degrees

- lens: US6853485B2/embodiment-8
- source: US6853485B2
- example: Embodiment 8, table 8 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.025
- object_field_mm: 3.0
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

- Object at a distance of 6 from surface 1.
- Stop: surface 1.
- Aperture: 0.3 mm diameter at the stop.
- Field: object heights up to 3.464.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | air |  |
| 2 | infinity | 2.5 | 1.4938 / 57.0 | acrylic |
| 3 | -2.5 | 3 | air | asphere |
| 4 | infinity | 2 | 1.4938 / 57.0 | acrylic |
| 5 | -26 | 24.7 | air | asphere |
| 6 | infinity | 2 | 1.4938 / 57.0 | acrylic |
| 7 | -9.2 | 25 | air | asphere |
| 8 | -4.3 | 1.2 | 1.5901 / 29.6 | polycarbonate, asphere |
| 9 | infinity | 2 | 1.4938 / 57.0 | acrylic |
| 10 | -3.61 | 28.35 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.64 |
| 5 | 57 |
| 7 | -1 |
| 8 | -0.3 |
| 10 | -0.7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -5.602 | mm | 0.039214 | printed | EFL |
| bf | image distance |  | 28.35 | mm | 0.14175 | printed | TH of the last surface |
| m | magnification |  | 1 |  | 0.01 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The indexes are those of the same tables in US5633754A, an earlier patent of the family, which
  prints them with four decimals. The table of indexes here has three.
- The aperture is the diameter of the entrance pupil in the table.
- Total field of view 60 degrees, numerical aperture 0.025 at the image (Table 20).
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
