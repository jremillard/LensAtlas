# Infrared imaging lens for 3 to 12 um in one focus, f/1.5

- lens: US4999005A/table-4
- source: US4999005A
- example: Table 4, in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.5
- wavelength_um: 10.0
- reading: AI

## Description

Six lenses in two groups of three. Each group uses three materials, so all infrared light from 3 to
12 um has the same focus and the same image size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The refractive indices at 10 um are those of the
  refractiveindex.info database: TI-20 taken as AMTIR-1 2.4981, TI-1173 as AMTIR-3 2.6022, germanium
  4.0043, zinc selenide 2.4065, zinc sulfide 2.2007.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 101.5.
- Half field: 2.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.48666 | 17.78 | 2.498100 | TI-20 (AMTIR-1) |
| 2 | -461.91881 | 0.127 | air |  |
| 3 | -450.33311 | 7.62 | 4.004312 | germanium |
| 4 | -1196.03825 | 0.127 | air |  |
| 5 | -3821.4173 | 6.35 | 2.406533 | zinc selenide |
| 6 | 178.48478 | 162.62187 | air |  |
| 7 | 43.60774 | 11.43 | 2.498100 | TI-20 (AMTIR-1) |
| 8 | 1626.01427 | 0.127 | air |  |
| 9 | 3421.56136 | 5.588 | 4.004312 | germanium |
| 10 | 267.10564 | 0.254 | air |  |
| 11 | 185.03062 | 5.588 | 2.406533 | zinc selenide |
| 12 | 39.84447 | 26.162 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 26.162 | mm | 0.17 | printed | last separation of the table, in inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 152.3 mm is calculated from the table.
- Check of the materials: with the indices of the database the image stays between 25.82 and 26.21
  mm behind the last surface for 3, 5, 8 and 12 um, as the patent promises. The printed distance is
  26.16 mm; the index of the glasses of 1989 is not known better than this.
- The patent gives inches. All lengths were multiplied by 25.4.
- The last row of the table (less than 0.003 inches) is a small shift of the focus and is left out.
- The entrance pupil is calculated from the printed f/1.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
