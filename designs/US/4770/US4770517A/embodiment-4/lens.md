# Laser scanning lens, 2 elements, 206.3 mm

- lens: US4770517A/embodiment-4
- source: US4770517A
- example: Embodiment 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 206.3
- half_field_deg: 30
- wavelength_um: 0.6328
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names the glasses BK7 and SF11 (Schott) but no index. The index is at 632.8 nm
  (helium-neon laser), calculated with the formula of the glass maker: only there do all five lenses
  have the printed focal length.

## System

- Object at infinity.
- Stop: 33.04 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.328 | 4.83 | BK7 |  |
| 2 | -24.162 | 1.21 | air |  |
| 3 | -906.043 | 6.04 | SF11 |  |
| 4 | -92.449 | 227.9649 | air |  |

BK7 has the index 1.51509 at 632.8 nm, SF11 1.77862.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 206.3 | mm | 0.825 | printed | data of Embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check of the scan: at 10, 20 and 30 degrees the beam lands at 36.0, 72.1 and 107.7 mm; the focal
  length times the angle gives 36.0, 72.1 and 108.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
