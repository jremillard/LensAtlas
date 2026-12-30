# Fourier inspection lens for patterned wafers, 10x, 442.5 nm

- lens: US4806774A/tables-1-and-2
- source: US4806774A
- example: Tables I and II, in text.md
- type: inspection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.4425
- reading: AI

## Description

Finds defects in the repeated patterns of a silicon wafer. The first five lenses form the Fourier
transform of the pattern in the middle of the system, where a photographic mask blocks the bright
dots that come from the regular pattern. The second five lenses turn what is left into an image 10
times larger, in which only the defects show.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are calculated for 442.5 nm from the glass catalogs for the glass names in the
  table; the patent prints only the names.

## System

- Object at a distance of 25.4 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.3.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.4604 | 7.62 | 1.788594 | surface b in the patent |
| 2 | -1550.4129 | 0.8196 | air | surface c in the patent |
| 3 | -59.1204 | 6.35 | 1.788594 | surface d in the patent |
| 4 | -42.6729 | 7.3181 | air | surface e in the patent |
| 5 | -25.8759 | 3.81 | 1.715683 | surface f in the patent |
| 6 | 31.6136 | 9.2731 | air | surface g in the patent |
| 7 | 395.2013 | 12.7 | 1.788594 | surface h in the patent |
| 8 | -46.9393 | 1.1064 | air | surface i in the patent |
| 9 | 76.1677 | 12.7 | 1.788594 | surface j in the patent |
| 10 | 1792.0762 | 23.061 | air | surface k in the patent |
| 11 | infinity | 1.5 | 1.532617 | spatial filter, stop |
| 12 | infinity | 12.7 | air | spatial filter |
| 13 | 44.9835 | 12.7 | 1.532617 | surface m in the patent |
| 14 | -108.6354 | 8.1484 | air | surface n in the patent |
| 15 | -186.5238 | 9.525 | 1.788594 | surface o in the patent |
| 16 | 56.7478 | 47.7058 | air | surface p in the patent |
| 17 | -12.2051 | 9.525 | 1.574533 | surface q in the patent |
| 18 | -16.9977 | 194.7294 | air | surface r in the patent |
| 19 | 70.7985 | 12.7 | 1.466149 | surface s in the patent |
| 20 | 88.1911 | 291.8083 | air | surface t in the patent |
| 21 | 203.8331 | 6.35 | 1.526025 | surface u in the patent |
| 22 | infinity | 55.9925 | air | surface v in the patent |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -10 |  | .7 | printed | tenfold magnification |
| f1 | focal length | of the first lens section, surfaces 1 to 10 | 60 | mm | 0.25 | printed | effective focal length of lens section 34 |
| f2 | focal length | of the second lens section, surfaces 13 to 22 | 600 | mm | 20 | printed | effective focal length of lens section 54 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected misprint: the radius of surface 7 (h in the patent) is printed as 295.2013. With
  395.2013 the first lens section has its printed focal length (60.08 against 59.05 mm), the object
  lies in its front focus as the text says, and the path difference on the axis falls from 7 to 0.9
  waves. No other change of one digit does all this.
- The second lens section has a focal length of 580.7 from its table; the text gives 600 as a round
  number. So the whole magnifies 9.4 times and not 10 times.
- The aperture is calculated: the text asks for a light cone of 15 to 20 degrees, 0.3 is the sine of
  17.5 degrees.
- The middle 10.16 mm of the spatial filter are blocked. The first image plane distance is the
  printed one.
- The light source of the machine is a laser at 442.5 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
