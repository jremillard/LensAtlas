# Three-element laser scanning lens for three colors, 277 mm

- lens: US6696681B2/example-2
- source: US6696681B2
- example: Example 2, table 2
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 33.5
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
- Stop: 16 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.6 | 5.9 | 1.713965 | SF10, printed 1.72825 / 28.32 |
| 2 | infinity | 4.1 | air |  |
| 3 | infinity | 10 | 1.511836 | N-BK7, printed 1.51680 / 64.20 |
| 4 | -77.75 | 4.5 | air |  |
| 5 | infinity | 10.5 | 1.511836 | N-BK7, printed 1.51680 / 64.20 |
| 6 | -115.4 | 316.057 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 750 nm | 276.541 | mm | 0.553082 | printed | example 2 |
| f23 | focal length of lenses 2 and 3 | 750 nm | 93.597 | mm | 0.187194 | printed | example 2 |
| f1 | size of the focal length of lens 1 (negative lens) | 750 nm | 112.901 | mm | 1.12901 | printed | example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for about 750 nm, the middle one of the three lasers of 680, 750 and
  810 nm: with the indexes at 750 nm all of them fit within 0.03 %; with the printed indexes for the
  d line they are off by about 1 %. So the indexes at 750 nm are written here, from the published
  formulas of the glasses.
- Check over the scan up to 33.5 degrees, light parallel at the mirror: the focus along the scan
  line lies between -1.7 and -0.0 mm from the image plane. The spot is at 163.5 mm at the end.
- Table 2 prints 326.057 for the last distance. 316.057 is right: the light comes together there, at
  every scan angle within 1.7 mm, and the spot then ends at 164.0 mm like in examples 1 and 3.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
