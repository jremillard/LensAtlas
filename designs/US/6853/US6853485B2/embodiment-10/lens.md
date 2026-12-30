# Whole endoscope with two relays, 8 pieces of glass or plastic, 80 degrees

- lens: US6853485B2/embodiment-10
- source: US6853485B2
- example: Embodiment 10, table 10 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.5
- numerical_aperture: 0.025
- object_field_mm: 4.0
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

- Object at a distance of 8 from surface 1.
- Stop: surface 1.
- Aperture: 0.2 mm diameter at the stop.
- Field: object heights up to 6.713.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | infinity | 3.8 | 1.8126 / 25.2 | SF6 |
| 3 | infinity | 1.8 | 1.7762 / 49.3 | LAH66 |
| 4 | -4.3 | 0.2 | air |  |
| 5 | 11.4 | 1.5 | 1.7762 / 49.3 | LAH66 |
| 6 | -17 | 10 | air |  |
| 7 | infinity | 2 | 1.7762 / 49.3 | LAH66 |
| 8 | -18.9 | 40.3 | air |  |
| 9 | 13 | 2 | 1.8550 / 23.6 | TIH53 |
| 10 | 8.5 | 2.5 | 1.4985 / 81.2 | FPL51 |
| 11 | -19.3 | 39.8 | air |  |
| 12 | infinity | 2 | 1.7762 / 49.3 | LAH66 |
| 13 | -8.34 | 20 | air |  |
| 14 | infinity | 2 | 1.7044 / 29.8 | SF15 |
| 15 | -8.83 | 14.04 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | 9E-04 | 2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.782 | mm | 0.026474 | printed | EFL |
| bf | image distance |  | 14.04 | mm | 0.12 | printed | TH of the last surface |
| m | magnification |  | -0.5 |  | 0.005 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The glass of the last lens is printed as SP15. SF15 of the glass table is meant.
- The indexes are those of the same tables in US5633754A, an earlier patent of the family, which
  prints them with four decimals. The table of indexes here has three.
- The aperture is the diameter of the entrance pupil in the table.
- Total field of view 80 degrees, numerical aperture 0.025 at the image (Table 20).
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
