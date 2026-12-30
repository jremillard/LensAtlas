# Wynne-Dyson projection system for flat panel displays, same size, NA 0.2

- lens: US5739964A/table-1
- source: US5739964A
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: LAKN7, KF6, SF2
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.2
- wavelength_um: 0.4358
- reading: AI

## Description

A projection system that copies a mask onto a large glass plate for flat panel displays at the same
size, by Etec Systems. It is a Wynne-Dyson system: the light goes through a prism and a cemented
group of three glasses to a concave mirror and back through the same glasses. The table runs from
the mask to the intermediate image in the middle of the folding prism. The real instrument has a
second, equal half behind it, which turns the image upright.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index at 436 nm: SF2 from the current Schott data. LAKN7 with the data of N-LAK7, which has the
  same index and dispersion. KF6 is not sold any more; its index was calculated from 517522 with the
  shape of the curve of N-KF9. The paraxial image fits the table within 0.002 mm.

## System

- Object at a distance of 15.173 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.2.
- Field: object heights up to 50.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 120.1329 | LAKN7 |  |
| 2 | sphere | infinity | 26.1855 | KF6 |  |
| 3 | sphere | -125.9625 | 143.5505 | SF2 |  |
| 4 | sphere | -280.7935 | 727.8927 | air |  |
| 5 | sphere | -1010.6241 | -727.8927 | mirror |  |
| 6 | sphere | -280.7935 | -143.5505 | SF2 |  |
| 7 | sphere | -125.9625 | -26.1855 | KF6 |  |
| 8 | sphere | infinity | -101.7174 | LAKN7 |  |
| 9 | sphere | infinity |  |  | image |

Materials are given by name. Index at 436 nm: LAKN7 1.665399, KF6 1.529857, SF2 1.672503.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 1 |  | 0.002 | printed | one-to-one system, in text.md |
| bf | paraxial image from the last surface of the table |  | -101.7174 | mm | 0.05 | printed | last space of Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prisms are given as plane blocks of glass, as in the patent. The 45 degree faces that fold the
  light are not in the table.
- The lens is corrected for 436 and 405 nm. At 405 nm (LAKN7 1.670407, KF6 1.534487, SF2 1.682312)
  the paraxial image moves by only 0.004 mm.
- The patent prints a largest path difference of 0.12 waves over the field and both colors for the
  whole system, and a usable field 41.7 mm wide.
- US5781346A is a division of this patent with the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
