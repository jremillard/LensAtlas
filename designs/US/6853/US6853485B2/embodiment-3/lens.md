# Whole endoscope with one relay, 3 pieces of glass or plastic, 60 degrees

- lens: US6853485B2/embodiment-3
- source: US6853485B2
- example: Embodiment 3, table 3 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.02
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
- Aperture: 0.24 mm diameter at the stop.
- Field: object heights up to 3.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | air |  |
| 2 | infinity | 3 | 1.4938 / 57.0 | acrylic |
| 3 | -4.7 | 51.3 | air | asphere |
| 4 | 25.7 | 7 | 1.4938 / 57.0 | acrylic |
| 5 | -11.7 | 18 | air | asphere |
| 6 | 7 | 2 | 1.4938 / 57.0 | acrylic |
| 7 | -13.477 | 6.717 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.65 |
| 5 | -2.9 |
| 7 | -560 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -3.217 | mm | 0.022519 | printed | EFL |
| bf | image distance |  | 6.717 | mm | 0.12 | printed | TH of the last surface |
| m | magnification |  | 1 |  | 0.01 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The indexes are those of the same tables in US5633754A, an earlier patent of the family, which
  prints them with four decimals. The table of indexes here has three.
- The aperture is the diameter of the entrance pupil in the table.
- Total field of view 60 degrees, numerical aperture 0.02 at the image (Table 20).
- US5633754A prints the conic constant of surface 7 as -56.00, this patent as -560.000. The value of
  this patent is kept.
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
