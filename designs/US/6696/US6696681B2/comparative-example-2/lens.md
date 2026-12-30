# Three-element laser scanning lens for three colors, comparative example 2

- lens: US6696681B2/comparative-example-2
- source: US6696681B2
- example: Comparative example 2, table 5
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 40
- wavelength_um: 0.75
- reading: AI

## Description

An f-theta lens for a printer that writes a color picture with three lasers of 680, 750 and 810 nm
at once, by Fuji Photo Film. One negative lens of heavy flint glass and two positive lenses of crown
glass, each with one flat side. The clock of each laser is tuned a little to make the three pictures
equally wide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 750 nm, calculated. The patent prints the values for the d line; they are
  in the remarks.

## System

- Object at infinity.
- Stop: 30 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -750 | 8 | 1.787708 | SF6, printed 1.80518 / 25.46 |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 15 | 1.511836 | N-BK7, printed 1.51680 / 64.20 |
| 4 | -138.027 | 10 | air |  |
| 5 | infinity | 23 | 1.511836 | N-BK7, printed 1.51680 / 64.20 |
| 6 | -305.808 | 247.195 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f23 | focal length of lenses 2 and 3 | 750 nm | 191.373 | mm | 0.382746 | printed | comparative example 2 |
| f1 | size of the focal length of lens 1 (negative lens) | 750 nm | 1439.45 | mm | 14.3945 | printed | comparative example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for about 750 nm, the middle one of the three lasers of 680, 750 and
  810 nm: with the indexes at 750 nm all of them fit within 0.03 %; with the printed indexes for the
  d line they are off by about 1 %. So the indexes at 750 nm are written here, from the published
  formulas of the glasses.
- Check over the scan up to 40 degrees, light parallel at the mirror: the focus along the scan line
  lies between -52.8 and -27.0 mm from the image plane. The spot is at 179.0 mm at the end.
- A comparative example: the patent shows it as a design that breaks its conditions.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
