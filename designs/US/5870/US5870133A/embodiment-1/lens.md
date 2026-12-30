# Laser scanning lens with cylinder lenses that make good for the temperature, half field 30 degrees

- lens: US5870133A/embodiment-1
- source: US5870133A
- example: First embodiment, TABLE 1, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: toroid or cylinder, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 30
- wavelength_um: 0.78
- reading: AI

## Description

The way of the light in a laser printer with two beams, by Minolta, from the parallel laser beam to
the drum. In front of the polygon stand a glass and a plastic cylinder lens of opposite power: when
the temperature changes, the plastic one shifts the focus just so much that it makes good for the
rest of the optics. Two simple lenses behind the polygon make the scan even, and a long plastic
cylinder lens near the drum images the face of the polygon onto it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Field: not given in the text.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: 12.78 | 3 | 1.51118 |  |
| 2 | sphere | infinity | 12.783 | air |  |
| 3 | sphere | infinity | 2.2 | 1.48457 |  |
| 4 | toroid | y: infinity, x: 4.846 | 70.002 | air |  |
| 5 | sphere | infinity | 33 | air | mirror face (the light goes straight on) |
| 6 | sphere | -254.411 | 7 | 1.51118 |  |
| 7 | sphere | 1098.901 | 30 | air |  |
| 8 | sphere | infinity | 15 | 1.82389 |  |
| 9 | sphere | -147.454 | 163.844 | air |  |
| 10 | toroid | y: infinity, x: 44.59 | 5 | 1.48457 |  |
| 11 | sphere | infinity | 131.039 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | field 0 deg | 131.039 | mm | 1.3 | printed | TABLE 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Row 2 of the table is printed with one word "infinity" too few: "2 infinity 12.783". 12.783 is
  taken as the distance, not as a radius; the light is then sharp on the drum in both directions.
- At the mirror face the light goes straight on here. The field of 30 degrees is a choice.
- Check over the scan of -30 to 30 degrees: along the scan line the focus is 0.9 to 1.5 mm behind
  the drum, across it 17.2 mm in front of the drum to 0.9 mm behind it. The beam lands 141.9 mm from
  the middle at 30 degrees.
- The text says that the two cylinder lenses have focal lengths of 30 and -16 mm; those of the table
  have 25 and -10 mm.
- The second embodiment (TABLE 9) is left out: the term j = 5 of its free-form face has lost its
  power of ten, and the printed rest is not sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
