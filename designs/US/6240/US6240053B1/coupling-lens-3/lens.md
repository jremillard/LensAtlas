# Weakly anamorphic coupling lens, f 15.75 and 16 mm

- lens: US6240053B1/coupling-lens-3
- source: US6240053B1
- example: Example 3 in text.md
- type: collimator lens
- elements: 1
- surfaces: sphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16
- wavelength_um: 0.785
- reading: AI

## Description

An anamorphic glass lens by Ricoh. It makes the beam of a laser diode nearly parallel and round at
the same time, because it has different focal lengths in the two directions. In this example the
difference is small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵.

## System

- Object at a distance of 65 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 7.25866, x: 7.17335 | 3 | 1.582 | coupling lens, anamorphic asphere |
| 2 | 27.84533 | 18.6619 | air | asphere |
| 3 | infinity | 0.2162487 | air |  |

Materials are the refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.690912 | 8.766664 | -0.000804117 | -0.00042634 | 0.000846433 | -0.00043915 | 0.465035 | 0.440182 | -0.528813 | -0.507486 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the YZ plane |  | 16 | mm | 0.064 | printed | text.md |
| fx | focal length in the XZ plane |  | 15.75 | mm | 0.063 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the thickness as "3.0 mm (or 4.0 mm)". With 3.0 mm the printed focal lengths come
  out.
- The printed object distance of 65 mm is taken as a point 65 mm before surface 1. The two
  directions have their focus 0.4 mm apart, the astigmatism of the laser.
- The table is read backwards, as in the patent: the parallel side (towards the disc) comes first,
  the laser is the image.
- Focus behind the last face: 18.878 mm in the YZ plane, 18.446 mm in the XZ plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
