# Window for use under water without color fringes (diver mask)

- lens: US6039445A/table-2
- source: US6039445A
- example: Tables 2 and 3, in text.md
- type: converter lens
- elements: 2
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.55
- reading: AI

## Description

A cemented window between sea water and air, for a diver mask, by the US Navy. A flat window under
water shows colored edges, because water bends each color differently. The curved inner faces cancel
this. The window as a whole has no power, so distant things stay sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object: at infinity, in a medium of index 1.34078.
- Stop: 20 behind surface 3, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Half field: 40 degrees.
- No image: the light goes to the eye or the camera at the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.467 | 3 | 1.58959 | polycarbonate |
| 2 | 546.245 | 7 | 1.49358 | acrylic |
| 3 | -330.98 | 20 | air |  |

Materials are given by their refractive index.

Refractive index at other wavelengths (Table 3):

| material | 0.480 um | 0.550 um | 0.620 um |
|---|---|---|---|
| sea water | 1.34389 | 1.34078 | 1.33861 |
| polycarbonate | 1.60065 | 1.58959 | 1.58257 |
| acrylic | 1.49832 | 1.49358 | 1.49027 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | focusing power of the whole window (afocal in the title) |  | 0 | 1/m | 0.05 | printed | text.md: title, afocal water-air lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated focal length: -201491 mm, so the window has practically no power.
- Misprint: sea water at 0.480 µm is printed 1.32389 in Table 3. Tables 1 and 5 have 1.34389.
- The field of 40 degrees in the water is the example of Table 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
